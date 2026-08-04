"""
fluxonium.py
============

Fluxonium qubit model.

Author: Rihan K
Project: Engineering Long-Coherence Fluxonium Qubits

This module defines the FluxoniumQubit class, which stores the
device parameters and computes important derived quantities used
throughout the project.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from src.constants import (
    DEFAULT_EJ,
    DEFAULT_EC,
    DEFAULT_EL,
    DEFAULT_FLUX,
    PHI_0,
)

from src.utils import (
    validate_positive,
    save_dataframe,
)


@dataclass
class FluxoniumQubit:
    """
    Fluxonium qubit model.

    Parameters
    ----------
    EJ : float
        Josephson energy (GHz)

    EC : float
        Charging energy (GHz)

    EL : float
        Inductive energy (GHz)

    flux : float
        External magnetic flux
        expressed in units of Φext / Φ0.
    """

    EJ: float = DEFAULT_EJ
    EC: float = DEFAULT_EC
    EL: float = DEFAULT_EL
    flux: float = DEFAULT_FLUX

    def __post_init__(self):

        validate_positive(self.EJ, "Josephson Energy")

        validate_positive(self.EC, "Charging Energy")

        validate_positive(self.EL, "Inductive Energy")

    # ==========================================================
    # Basic Properties
    # ==========================================================

    @property
    def plasma_frequency(self):
        """
        Approximate plasma frequency.

        ωp ≈ √(8EJEC)
        """

        return np.sqrt(8 * self.EJ * self.EC)

    @property
    def impedance(self):
        """
        Approximate circuit impedance.

        Z ∝ √(EL / EC)

        Dimensionless quantity useful for comparisons.
        """

        return np.sqrt(self.EL / self.EC)

    @property
    def beta(self):
        """
        Dimensionless inductive ratio.

        β = EJ / EL
        """

        return self.EJ / self.EL

    # ==========================================================
    # Fluxonium Potential
    # ==========================================================

    def potential(self, phi):
        """
        Fluxonium potential.

        U(φ) =
        0.5 EL (φ-2πΦ)^2
        − EJ cos(φ)
        """

        phi_ext = 2 * np.pi * self.flux

        return (
            0.5
            * self.EL
            * (phi - phi_ext) ** 2
            - self.EJ * np.cos(phi)
        )

    # ==========================================================
    # Numerical Grid
    # ==========================================================

    def phase_grid(
        self,
        minimum=-4 * np.pi,
        maximum=4 * np.pi,
        points=1000,
    ):

        return np.linspace(
            minimum,
            maximum,
            points,
        )

    # ==========================================================
    # Parameter Summary
    # ==========================================================

    def summary(self):

        print()

        print("=" * 60)

        print("Fluxonium Qubit Parameters")

        print("=" * 60)

        print(f"EJ     : {self.EJ:.3f} GHz")

        print(f"EC     : {self.EC:.3f} GHz")

        print(f"EL     : {self.EL:.3f} GHz")

        print(f"Flux   : {self.flux:.3f} Φ₀")

        print()

        print(f"Plasma Frequency : {self.plasma_frequency:.3f} GHz")

        print(f"Beta             : {self.beta:.3f}")

        print(f"Impedance        : {self.impedance:.3f}")

        print("=" * 60)

    # ==========================================================
    # Export Parameters
    # ==========================================================

    def to_dataframe(self):

        return pd.DataFrame({

            "Parameter": [

                "Josephson Energy",

                "Charging Energy",

                "Inductive Energy",

                "External Flux",

                "Plasma Frequency",

                "Beta",

                "Impedance",

            ],

            "Value": [

                self.EJ,

                self.EC,

                self.EL,

                self.flux,

                self.plasma_frequency,

                self.beta,

                self.impedance,

            ],

            "Units": [

                "GHz",

                "GHz",

                "GHz",

                "Φ₀",

                "GHz",

                "-",

                "-",

            ]

        })

    def save_parameters(
        self,
        filename="device_parameters.csv",
    ):

        df = self.to_dataframe()

        save_dataframe(df, filename)

        return df