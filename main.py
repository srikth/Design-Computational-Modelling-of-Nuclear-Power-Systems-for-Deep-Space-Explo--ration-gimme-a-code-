
from dataclasses import dataclass
import numpy as np
import matplotlib
matplotlib.use("Agg")          # remove this line for interactive windows
import matplotlib.pyplot as plt

SIGMA = 5.670e-8               # Stefan-Boltzmann, W/m^2/K^4
SOLAR_1AU = 1361.0             # W/m^2

# ---------- Mission ----------
@dataclass
class Mission:
    power_req_We: float = 1000.0   # electrical load
    years: float = 15.0            # mission duration
    final_AU: float = 30.0         # distance at end (Neptune ~30 AU)

    def time(self, n=300):
        return np.linspace(0, self.years, n)

    def distance(self, t):         # simplified linear cruise from 1 AU
        return 1.0 + (self.final_AU - 1.0) * t / self.years

# ---------- Radioisotope thermoelectric generator ----------
@dataclass
class RTG:                         # defaults approximate the GPHS-RTG (Pu-238, SiGe)
    q_bol: float = 4400.0          # W thermal at beginning of life
    p_bol: float = 290.0           # W electric at beginning of life
    mass: float = 57.0             # kg per unit
    half_life: float = 87.7        # years
    tc_degradation: float = 0.008  # thermocouple loss per year (approx.)

    def power(self, t):
        decay = np.exp(-np.log(2) * t / self.half_life)
        return self.p_bol * decay * (1 - self.tc_degradation) ** t

    def units_needed(self, m: Mission):   # sized for END of life
        return int(np.ceil(m.power_req_We / self.power(m.years)))

# ---------- Fission reactor + Stirling conversion ----------
@dataclass
class FissionStirling:
    T_hot: float = 1050.0          # K, heater head
    T_cold: float = 450.0          # K, heat rejection
    carnot_fraction: float = 0.45  # real / Carnot efficiency
    T_sink: float = 200.0          # K, effective sink (conservative near 1 AU)
    emissivity: float = 0.85
    fin_eff: float = 0.85
    areal_density: float = 6.0     # kg/m^2 of radiator panel

    @property
    def efficiency(self):
        return self.carnot_fraction * (1 - self.T_cold / self.T_hot)

    def thermal_power(self, P_e):
        return P_e / self.efficiency

    def radiator_area(self, P_e):  # flat panel radiating from both faces
        q_rej = self.thermal_power(P_e) - P_e
        flux = 2 * self.emissivity * self.fin_eff * SIGMA * (self.T_cold**4 - self.T_sink**4)
        return q_rej / flux

    def system_mass(self, P_e):    # empirical fit: ~400 kg @1 kWe, ~1500 kg @10 kWe
        return 400.0 * (P_e / 1000.0) ** 0.57

    def u235_burned_kg(self, P_e, years):  # ~1.23 g U-235 per MWd thermal
        return self.thermal_power(P_e) / 1e6 * years * 365.25 * 1.23e-3

# ---------- Solar array (baseline for comparison) ----------
@dataclass
class Solar:
    efficiency: float = 0.30
    degradation: float = 0.01      # per year
    areal_density: float = 3.0     # kg/m^2

    def power_per_m2(self, r_AU, t):
        return SOLAR_1AU / r_AU**2 * self.efficiency * (1 - self.degradation) ** t

    def area_needed(self, m: Mission):     # worst case: end of mission
        return m.power_req_We / self.power_per_m2(m.final_AU, m.years)

# ---------- Analysis ----------
def report(m, rtg, fis, sol):
    n = rtg.units_needed(m)
    P = m.power_req_We
    A_sol = sol.area_needed(m)
    print(f"Mission: {P:.0f} We, {m.years:.0f} yr, out to {m.final_AU:.0f} AU\n")
    print(f"RTG:     {n} units, {n*rtg.mass:.0f} kg, "
          f"{n*rtg.q_bol/250*0.6:.0f} kg PuO2 (approx.), EOL {n*rtg.power(m.years):.0f} We")
    print(f"Fission: {fis.thermal_power(P)/1000:.2f} kWt, efficiency {fis.efficiency:.1%}, "
          f"radiator {fis.radiator_area(P):.2f} m^2 "
          f"({fis.radiator_area(P)*fis.areal_density:.0f} kg), system {fis.system_mass(P):.0f} kg, "
          f"U-235 burned {fis.u235_burned_kg(P, m.years)*1000:.0f} g")
    print(f"Solar:   {A_sol:.0f} m^2, {A_sol*sol.areal_density:.0f} kg (array only)")

def plots(m, rtg, fis, sol):
    fig, ax = plt.subplots(2, 2, figsize=(12, 9))

    t = m.time()
    n = rtg.units_needed(m)
    a = ax[0, 0]
    a.plot(t, n * rtg.power(t), label=f"RTG x{n}")
    a.plot(t, np.full_like(t, m.power_req_We), label="Fission (throttled to load)")
    a.plot(t, sol.area_needed(m) * sol.power_per_m2(m.distance(t), t), label="Solar (EOL-sized)")
    a.set(yscale="log", xlabel="Years", ylabel="Power (We)", title="Power over mission")
    a.legend()

    P = np.linspace(100, 10000, 200)
    A_sol = m.power_req_We
    a = ax[0, 1]
    a.plot(P/1000, [rtg.units_needed(Mission(p, m.years, m.final_AU))*rtg.mass for p in P], label="RTG")
    a.plot(P/1000, fis.system_mass(P), label="Fission")
    a.plot(P/1000, [sol.area_needed(Mission(p, m.years, m.final_AU))*sol.areal_density for p in P], label="Solar")
    a.set(yscale="log", xlabel="Power (kWe)", ylabel="Mass (kg)", title="Mass vs power")
    a.legend()

    Tc = np.linspace(300, 700, 200)
    eff, area, mass = [], [], []
    for T in Tc:
        f = FissionStirling(T_cold=T)
        eff.append(f.efficiency * 100)
        area.append(f.radiator_area(m.power_req_We))
    a = ax[1, 0]
    a.plot(Tc, area)
    best = Tc[int(np.argmin(area))]
    a.axvline(best, ls="--", c="k", label=f"Minimum area at {best:.0f} K")
    a.set(xlabel="Cold-side temperature (K)", ylabel="Radiator area (m²)", title="Radiator trade study")
    a.legend()

    a = ax[1, 1]
    a.plot(Tc, eff)
    a.set(xlabel="Cold-side temperature (K)", ylabel="Efficiency (%)", title="Conversion efficiency")

    for a in ax.flat:
        a.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("space_power_results.png", dpi=150)
    print("\nPlots saved to space_power_results.png")

if __name__ == "__main__":
    mission, rtg, fis, sol = Mission(), RTG(), FissionStirling(), Solar()
    report(mission, rtg, fis, sol)
    plots(mission, rtg, fis, sol)
