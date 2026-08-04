"""
constants.py
=============

Physical constants and default Fluxonium device parameters.

Author: Rihan K
Project: Engineering Long-Coherence Fluxonium Qubits

This module centralizes all physical constants and default circuit
parameters used throughout the repository.

References
----------
CODATA 2022 Physical Constants
Devoret & Schoelkopf (2013)
Manucharyan et al., Science 326, 113 (2009)
"""

from __future__ import annotations

import numpy as np

# =============================================================================
# Fundamental Physical Constants (SI Units)
# =============================================================================

#: Speed of light in vacuum (m/s)
C = 299_792_458

#: Vacuum permeability (H/m)
MU_0 = 4 * np.pi * 1e-7

#: Vacuum permittivity (F/m)
EPSILON_0 = 1 / (MU_0 * C**2)

#: Elementary charge (C)
E_CHARGE = 1.602176634e-19

#: Planck constant (J·s)
H = 6.62607015e-34

#: Reduced Planck constant (J·s)
HBAR = H / (2 * np.pi)

#: Boltzmann constant (J/K)
K_B = 1.380649e-23

# =============================================================================
# Superconducting Circuit Constants
# =============================================================================

#: Magnetic flux quantum Φ0 (Weber)
PHI_0 = H / (2 * E_CHARGE)

#: Reduced flux quantum Φ0 / 2π (Weber)
PHI_0_REDUCED = PHI_0 / (2 * np.pi)

#: Quantum resistance (Ohm)
R_K = H / E_CHARGE**2

#: Cooper-pair resistance quantum (Ohm)
R_Q = R_K / 4

# =============================================================================
# Unit Conversions
# =============================================================================

GHz = 1e9
MHz = 1e6
kHz = 1e3

ns = 1e-9
us = 1e-6
ms = 1e-3

fF = 1e-15
pF = 1e-12

nH = 1e-9
uH = 1e-6

mA = 1e-3
uA = 1e-6
nA = 1e-9

mK = 1e-3

# =============================================================================
# Typical Fluxonium Parameters
#
# These are representative values from literature.
# Individual scripts may overwrite these.
# =============================================================================

#: Josephson energy (GHz)
DEFAULT_EJ = 8.9

#: Charging energy (GHz)
DEFAULT_EC = 2.5

#: Inductive energy (GHz)
DEFAULT_EL = 0.52

#: External magnetic flux (Φext / Φ0)
DEFAULT_FLUX = 0.5

#: Hilbert-space cutoff
DEFAULT_CUTOFF = 120

# =============================================================================
# Fabrication Parameters
# =============================================================================

#: Typical Josephson junction area (µm²)
DEFAULT_JJ_AREA = 0.04

#: Typical oxide thickness (nm)
DEFAULT_BARRIER_THICKNESS = 2.0

#: Typical critical current density (A/cm²)
DEFAULT_JC = 100

#: Typical superinductor inductance (µH)
DEFAULT_SUPERINDUCTOR = 1.0

# =============================================================================
# Cryogenic Environment
# =============================================================================

#: Dilution refrigerator base temperature (Kelvin)
BASE_TEMPERATURE = 0.010

#: Room temperature (Kelvin)
ROOM_TEMPERATURE = 300.0

# =============================================================================
# Numerical Parameters
# =============================================================================

#: Default number of points in parameter sweeps
NUM_POINTS = 500

#: Default DPI for saved figures
FIGURE_DPI = 300

#: Default image format
IMAGE_FORMAT = "png"

#: Random seed for reproducibility
RANDOM_SEED = 42

# =============================================================================
# Plot Styling
# =============================================================================

FIGURE_WIDTH = 8
FIGURE_HEIGHT = 5

LINE_WIDTH = 2.5

FONT_SIZE = 12

TITLE_SIZE = 15

LABEL_SIZE = 13

TICK_SIZE = 11

# =============================================================================
# Colors
# =============================================================================

PRIMARY_COLOR = "#1565C0"
SECONDARY_COLOR = "#E64A19"
GRID_COLOR = "#D3D3D3"

# =============================================================================
# End of File
# =============================================================================