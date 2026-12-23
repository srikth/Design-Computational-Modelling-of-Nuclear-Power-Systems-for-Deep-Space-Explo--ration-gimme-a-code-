# Design and Computational Modelling of Nuclear Power Systems for Deep-Space Exploration

<p align="center">
  <strong>Comparative Computational Analysis of Nuclear and Solar Power Architectures for Long-Duration Space Missions</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy" />
  <img src="https://img.shields.io/badge/Matplotlib-Scientific%20Visualization-11557c" />
  <img src="https://img.shields.io/badge/Domain-Computational%20Physics-purple" />
  <img src="https://img.shields.io/badge/Research-Space%20Systems-black" />
</p>

## Overview

Reliable electrical power generation is one of the fundamental engineering challenges of long-duration deep-space exploration. As spacecraft travel farther from the Sun, the availability of solar energy decreases substantially, creating a need for alternative power-generation architectures capable of supporting scientific instruments, communication systems, thermal management, and spacecraft operations.

This project develops a Python-based computational framework for modelling and comparing three spacecraft power-generation technologies:

1. **Radioisotope Thermoelectric Generators (RTGs):** Electrical power generation through the radioactive decay of Plutonium-238.
2. **Fission Reactor with Stirling Conversion:** Nuclear thermal energy converted into electricity through a Stirling engine.
3. **Solar Photovoltaic Arrays:** Solar energy conversion with distance-dependent irradiance and degradation.

The computational framework investigates electrical power evolution, thermodynamic efficiency, thermal rejection, radiator sizing, system mass scaling, and approximate nuclear fuel consumption.

A representative deep-space mission extending from 1 AU to 30 AU over 15 years is used as the baseline for comparative analysis.

## Research Objectives

- Develop computational models for radioisotope and nuclear fission power-generation systems.
- Investigate radioactive decay and thermoelectric degradation over extended mission durations.
- Evaluate thermal-to-electrical conversion efficiency using thermodynamic relationships.
- Estimate spacecraft radiator requirements using Stefan-Boltzmann radiation.
- Analyse system mass scaling across different electrical power requirements.
- Estimate approximate U-235 consumption for continuous reactor operation.
- Investigate photovoltaic performance under decreasing solar irradiance.
- Compare nuclear and solar power architectures for outer Solar System missions.

## Mission Configuration

The baseline simulation uses the following parameters:

| Parameter | Value |
|---|---:|
| Beginning heliocentric distance | 1 AU |
| Final heliocentric distance | 30 AU |
| Mission duration | 15 years |
| Required electrical power | 1 kWe |
| RTG fuel isotope | Pu-238 |
| RTG half-life | 87.7 years |
| RTG beginning-of-life electrical power | 290 We |
| Fission hot-side temperature | 1050 K |
| Fission cold-side temperature | 450 K |
| Carnot efficiency fraction | 45% |
| Solar cell efficiency | 30% |

These values represent illustrative modelling assumptions rather than a complete specification for an operational spacecraft.

## Mathematical Framework

### 1. Mission Trajectory

The spacecraft heliocentric distance is approximated using a linear radial trajectory:

\[
r(t)=1+\frac{(r_f-1)t}{T}
\]

where:

- \(r(t)\): heliocentric distance in AU.
- \(r_f\): final heliocentric distance.
- \(T\): total mission duration.
- \(t\): elapsed mission time.

### 2. Radioisotope Thermoelectric Generator

The RTG electrical output is modelled through radioactive decay and thermoelectric degradation:

\[
P_{\mathrm{RTG}}(t)=P_0
e^{-\lambda t}(1-d)^t
\]

The radioactive decay constant is:

\[
\lambda=\frac{\ln 2}{T_{1/2}}
\]

where \(T_{1/2}\) is the half-life of Plutonium-238.

The number of RTG units required to satisfy the end-of-mission electrical demand is:

\[
N_{\mathrm{RTG}}=
\left\lceil
\frac{P_{\mathrm{required}}}
{P_{\mathrm{RTG}}(T)}
\right\rceil
\]

The model incorporates the discrete nature of RTG unit sizing.

### 3. Fission Reactor and Stirling Conversion

The fission system converts nuclear thermal energy into electrical energy through a Stirling conversion architecture.

The approximate conversion efficiency is:

\[
\eta=f_C\left(1-\frac{T_c}{T_h}\right)
\]

where:

- \(f_C\): assumed fraction of Carnot efficiency.
- \(T_h\): hot-side temperature.
- \(T_c\): cold-side temperature.

Required thermal power:

\[
P_{\mathrm{thermal}}=\frac{P_e}{\eta}
\]

Rejected thermal power:

\[
Q_{\mathrm{rejected}}=
P_{\mathrm{thermal}}-P_e
\]

### 4. Radiator Thermal Modelling

The radiator area is estimated through the Stefan-Boltzmann radiation equation:

\[
A_{\mathrm{radiator}}=
\frac{Q_{\mathrm{rejected}}}
{2\epsilon\eta_f\sigma
(T_c^4-T_{\mathrm{sink}}^4)}
\]

where:

- \(\epsilon\): radiator emissivity.
- \(\eta_f\): radiator fin efficiency.
- \(\sigma\): Stefan-Boltzmann constant.
- \(T_{\mathrm{sink}}\): effective radiative sink temperature.

The factor of two represents radiation from both radiator surfaces.

### 5. Fission System Mass Scaling

The computational model uses an empirical power-law relationship:

\[
M_{\mathrm{system}}=
400\left(\frac{P_e}{1000}\right)^{0.57}
\]

This relationship represents an assumed preliminary mass-scaling approximation and is not derived from a detailed reactor component design.

### 6. Nuclear Fuel Consumption

Approximate U-235 consumption is calculated using an assumed specific consumption factor:

\[
m_{U235}=
\frac{P_{\mathrm{thermal}}}{10^6}
T(365.25)(1.23\times10^{-3})
\]

The result represents an idealized energy-based consumption estimate rather than a detailed reactor fuel depletion or burnup calculation.

### 7. Solar Photovoltaic Modelling

Solar irradiance follows the inverse-square law:

\[
S(r)=\frac{S_0}{r^2}
\]

Electrical power per unit area is:

\[
P_{\mathrm{solar}}=
\frac{S_0}{r^2}
\eta_{\mathrm{solar}}(1-d_s)^t
\]

The required solar array area is:

\[
A_{\mathrm{solar}}=
\frac{P_{\mathrm{required}}}
{P_{\mathrm{solar}}(r_f,T)}
\]

The array is sized to satisfy the end-of-mission electrical demand.

## Computational Methodology

The framework is implemented using Python dataclasses and numerical computation.

| Module | Function |
|---|---|
| `Mission` | Mission duration, power demand, and distance modelling |
| `RTG` | Radioactive decay, electrical degradation, and unit sizing |
| `FissionStirling` | Thermal conversion, efficiency, radiator sizing, and fuel consumption |
| `Solar` | Solar irradiance, photovoltaic degradation, and array sizing |
| `report()` | Comparative numerical analysis |
| `plots()` | Graphical visualization and engineering trade studies |

NumPy provides numerical computation and array operations, while Matplotlib is used to generate scientific plots.

## Simulation Results

The model generates four principal visualizations to investigate the comparative performance of the three power architectures.

### 1. Power Evolution over Mission Duration

![Power over mission duration](space_power_results.png)

The simulation compares the electrical power output of the RTG, fission, and solar architectures throughout the mission.

Key observations:

- Five RTG units are selected to satisfy the end-of-mission electrical requirement.
- RTG output decreases over time because of radioactive decay and thermoelectric degradation.
- The fission system maintains a constant 1 kWe electrical output under the assumed throttled operating condition.
- The solar array is sized for operation at 30 AU, resulting in substantial excess power generation near the beginning of the mission.

### 2. System Mass versus Electrical Power

The mass-scaling analysis evaluates the relationship between electrical power demand and estimated system mass.

Key observations:

- RTG mass increases in discrete steps because generator units cannot be fractionally allocated.
- Fission-system mass follows the assumed empirical power-law relationship.
- Solar-array mass increases substantially with electrical power demand at the specified outer Solar System distance.

This comparison illustrates the importance of power-system mass in spacecraft architecture selection.

### 3. Radiator Thermal Trade Study

The radiator analysis investigates the relationship between cold-side temperature and required thermal rejection area.

The results demonstrate that increasing the cold-side temperature reduces radiator area through the fourth-power dependence of thermal radiation.

The smallest radiator area within the investigated 300–700 K interval occurs at its upper boundary of 700 K.

However, this does not establish 700 K as the optimal operating temperature because increasing cold-side temperature also reduces conversion efficiency.

### 4. Thermodynamic Conversion Efficiency

The Stirling conversion efficiency is investigated across the cold-side temperature range.

The simulation demonstrates the trade-off between thermodynamic efficiency and radiator requirements.

Higher cold-side temperatures reduce the temperature difference available for conversion and consequently decrease the estimated Carnot-based efficiency.

The results highlight the importance of balancing thermal efficiency, heat rejection, and spacecraft system mass.

## Technologies and Tools

| Technology | Application |
|---|---|
| Python | Computational implementation |
| NumPy | Numerical modelling |
| Matplotlib | Scientific visualization |
| Dataclasses | Modular system modelling |
| Thermodynamics | Thermal conversion analysis |
| Numerical Methods | Parametric simulation |
| Computational Physics | Physical system modelling |

## Installation and Execution

### Clone the repository

```bash
git clone https://github.com/srikth/Design-Computational-Modelling-of-Nuclear-Power-Systems-for-Deep-Space-Explo--ration-.git
```

### Navigate into the repository

```bash
cd Design-Computational-Modelling-of-Nuclear-Power-Systems-for-Deep-Space-Explo--ration-
```

### Install dependencies

```bash
pip install numpy matplotlib
```

### Run the simulation

```bash
python main.py
```

The program generates:

- A comparative numerical report.
- RTG power degradation estimates.
- Fission-system thermal and mass estimates.
- Solar array sizing estimates.
- A four-panel simulation figure saved as `space_power_results.png`.

## Project Structure

```text
Design-Computational-Modelling-of-Nuclear-Power-Systems/
│
├── main.py
│
├── space_power_results.png
│
├── README.md
│
└── requirements.txt
```

## Model Assumptions and Limitations

This project is a preliminary computational systems study. It is not a flight-qualified spacecraft power-system design.

Current modelling assumptions include:

- Simplified linear radial mission trajectory.
- Exponential radioactive decay and approximate thermoelectric degradation.
- Fixed fractional Carnot efficiency for Stirling conversion.
- Idealized two-sided radiator radiation.
- Constant effective radiative sink temperature.
- Empirical fission-system mass scaling.
- Simplified nuclear fuel consumption estimation.
- Constant solar-cell efficiency apart from assumed annual degradation.

The present implementation does not explicitly model reactor kinetics, detailed fuel burnup, radiation shielding, spacecraft attitude, thermal cycling, component reliability, or planetary infrared and reflected solar heat loads.

These limitations should be considered when interpreting the comparative results.

## Future Research Directions

Potential extensions include:

1. **Advanced Mission Trajectory Modelling:** Incorporating orbital mechanics and realistic interplanetary transfer trajectories.
2. **Thermal-Hydraulic Analysis:** Developing more detailed reactor and spacecraft heat-transfer models.
3. **Nuclear Fuel Burnup:** Incorporating reactor operating lifetime, fuel utilization, and depletion.
4. **Radiation Shielding:** Estimating shielding requirements and associated spacecraft mass.
5. **Multi-Objective Optimization:** Balancing system mass, conversion efficiency, radiator area, and reliability.
6. **Uncertainty Quantification:** Investigating parameter sensitivity and uncertainty propagation.
7. **Advanced Power Conversion:** Comparing Stirling, Brayton, and thermoelectric conversion architectures.
8. **Mission-Specific Analysis:** Applying the framework to future outer Solar System robotic exploration missions.

## Scientific Significance

The project provides a computational foundation for investigating the energy requirements of long-duration deep-space missions.

By integrating radioactive decay, nuclear thermal conversion, heat rejection, solar irradiance, and mass-scaling relationships, the framework enables preliminary comparisons of alternative spacecraft power-generation architectures.

The broader research direction is to develop increasingly realistic computational models for nuclear-electric spacecraft systems and their application to exploration beyond the inner Solar System.

## Author

**Srikanth Shanmugam**

Computational Physics | Applied Physics | Astronomy and Astrophysics

- GitHub: [@srikth](https://github.com/srikth)

---

**Keywords:** Deep-Space Exploration, Nuclear Power Systems, Radioisotope Thermoelectric Generators, Plutonium-238, Nuclear Fission, Stirling Engines, Spacecraft Engineering, Computational Physics, Thermodynamics, Scientific Computing, Numerical Modelling.

