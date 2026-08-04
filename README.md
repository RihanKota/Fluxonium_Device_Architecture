# Engineering Long-Coherence Fluxonium Qubits: Device Architecture

<div align="center">

# Fluxonium Device Architecture

**A Hardware-Focused Research Repository for Superconducting Quantum Computing**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Quantum Hardware](https://img.shields.io/badge/Quantum-Hardware-purple)
![Research](https://img.shields.io/badge/Research-Fluxonium-green)
![Status](https://img.shields.io/badge/Status-Active-success)

</div>

---

# Project Overview

This repository explores the **architecture, physics, and simulation of Fluxonium superconducting qubits** with an emphasis on **quantum hardware engineering**.

Unlike repositories that focus primarily on quantum algorithms, this project investigates the physical implementation of Fluxonium devices, including their circuit architecture, Hamiltonian formulation, energy spectrum, transition frequencies, and design parameters.

The repository combines:

- Learning notebooks
- Numerical simulations
- Hardware modeling
- Data analysis
- Publication-quality visualizations

making it suitable for students preparing for research internships in **superconducting quantum hardware**.

---

# Objectives

This project aims to

- Understand the physical architecture of Fluxonium qubits.
- Model superconducting circuits using circuit quantum electrodynamics.
- Construct the Fluxonium Hamiltonian.
- Compute energy eigenstates numerically.
- Analyze transition frequencies.
- Study the effect of external magnetic flux.
- Generate reusable datasets and figures.
- Build a hardware-oriented research portfolio.

---

# Repository Structure

```text
Fluxonium Device Architecture/

│
├── README.md
│
├── Resources/
│   │
│   ├── Notebooks/
│   │   ├── 1_Basic_Fluxonium_Circuit_Components.ipynb
│   │   ├── 2_Intro_to_Fluxonium_Qubit.ipynb
│   │   ├── 3_Physical_Architecture.ipynb
│   │   ├── 4_Circuit_Hamiltonian.ipynb
│   │   └── 5_Comparison_with_Other_Qubits.ipynb
│   │
│   ├── Pdf/
│   │
│   └── PPT/
│
├── src/
│   ├── constants.py
│   ├── fluxonium.py
│   ├── hamiltonian.py
│   ├── operators.py
│   ├── plotting.py
│   ├── noise.py
│   ├── coherence.py
│   ├── materials.py
│   └── utils.py
│
├── scripts/
│   ├── architecture_demo.py
│   ├── plot_potential.py
│   ├── energy_spectrum.py
│   ├── flux_sweep.py
│   ├── parameter_scan.py
│   ├── coherence_analysis.py
│   └── generate_all_figures.py
│
├── results/
│   ├── figures/
│   ├── csv/
│   ├── tables/
│   └── reports/
│
└── tests/
```

---

# Learning Resources

The **Resources** folder contains educational material developed while building this project.

## Notebook 1

### Basic Fluxonium Circuit Components

Topics

- Josephson Junction
- Capacitor
- Superinductor
- Superconducting Loop

---

## Notebook 2

### Introduction to Fluxonium Qubits

Topics

- Why Fluxonium?
- Historical Development
- Advantages over Transmons
- Applications

---

## Notebook 3

### Physical Architecture

Topics

- Circuit Layout
- Device Geometry
- Fabrication Overview
- Cryogenic Environment

---

## Notebook 4

### Circuit Hamiltonian

Topics

- Quantization
- Canonical Variables
- Hamiltonian Derivation
- Numerical Diagonalization

---

## Notebook 5

### Comparison with Other Superconducting Qubits

Comparison of

- Fluxonium
- Transmon
- Flux Qubit
- Charge Qubit
- Phase Qubit

---

# Simulation Workflow

```text
Circuit Parameters
        │
        ▼
Fluxonium Model
        │
        ▼
Hamiltonian Construction
        │
        ▼
Matrix Diagonalization
        │
        ▼
Energy Eigenvalues
        │
        ▼
Flux Sweep
        │
        ▼
Transition Frequencies
        │
        ▼
Figures + CSV
```

---

# Generated Results

The simulation automatically produces

| Result | Description |
|----------|------------|
| Device Parameters | Circuit constants |
| Fluxonium Potential | Potential energy landscape |
| Energy Spectrum | Lowest eigenenergies |
| Flux Sweep | Energy vs magnetic flux |
| Transition Frequencies | Microwave transitions |
| CSV Files | Numerical datasets |
| Reports | Summary outputs |

---

# Results

## Fluxonium Potential

```
results/figures/fluxonium_potential.png
```

Shows the potential energy landscape of the Fluxonium circuit.

---

## Energy Spectrum

```
results/figures/flux_spectrum.png
```

Illustrates the evolution of energy eigenstates as a function of external magnetic flux.

---

## Energy Levels

```
results/figures/energy_levels.png
```

Displays the lowest eigenenergies obtained from Hamiltonian diagonalization.

---

## Transition Frequencies

```
results/figures/transition_frequencies.png
```

Shows the microwave transition frequencies between adjacent energy levels.

---

# Numerical Data

Simulation data is exported as CSV files.

```
results/csv/

device_parameters.csv

energy_levels.csv

flux_sweep.csv

potential_data.csv

transition_frequencies.csv
```

These datasets can be reused for

- MATLAB
- Python
- Origin
- Excel
- Machine Learning
- Further research

---

# Source Code

The source code is organized into independent modules.

| File | Purpose |
|------|----------|
| constants.py | Physical constants |
| fluxonium.py | Fluxonium model |
| operators.py | Quantum operators |
| hamiltonian.py | Hamiltonian construction |
| plotting.py | Plot generation |
| coherence.py | Coherence calculations |
| noise.py | Noise models |
| materials.py | Material properties |
| utils.py | Utility functions |

---

# Running the Project

Generate all figures

```bash
python -m scripts.generate_all_figures
```

Generate only the potential

```bash
python -m scripts.plot_potential
```

Energy spectrum

```bash
python -m scripts.energy_spectrum
```

Flux sweep

```bash
python -m scripts.flux_sweep
```

---

# Future Improvements

Planned additions include

- Wavefunction visualization
- Anharmonicity calculations
- Noise sensitivity analysis
- Coherence time estimation
- Superinductor optimization
- Material comparison
- Fabrication tolerance analysis
- Automated report generation
- Device optimization algorithms

---

# Skills Demonstrated

- Quantum Mechanics
- Circuit Quantum Electrodynamics
- Superconducting Circuits
- Numerical Linear Algebra
- Hamiltonian Simulation
- Python Scientific Computing
- Data Visualization
- Scientific Documentation

---

# Author

**Rihan K**

Research Interests

- Quantum Hardware
- Superconducting Qubits
- Fluxonium Devices
- Circuit Quantum Electrodynamics
- Quantum Engineering

---

# License

This project is intended for educational and research purposes.
