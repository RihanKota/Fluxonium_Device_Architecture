"""
operators.py
============

Quantum operators for Fluxonium simulations.

This module generates the operators required to construct the
Fluxonium Hamiltonian.

Author: Rihan K
Project:
Engineering Long-Coherence Fluxonium Qubits
"""

from __future__ import annotations

import numpy as np


class Operators:
    """
    Generate operators in the phase basis.

    Parameters
    ----------
    cutoff : int
        Dimension of the Hilbert space.
    phi_max : float
        Maximum phase considered.
    """

    def __init__(
        self,
        cutoff: int = 151,
        phi_max: float = 8 * np.pi,
    ):

        if cutoff < 5:
            raise ValueError(
                "Cutoff should be at least 5."
            )

        self.cutoff = cutoff
        self.phi_max = phi_max

        # Uniform phase grid
        self.phi = np.linspace(
            -phi_max,
            phi_max,
            cutoff,
        )

        self.dphi = self.phi[1] - self.phi[0]

    # ======================================================
    # Identity
    # ======================================================

    @property
    def I(self):

        return np.eye(self.cutoff)

    # ======================================================
    # Phase Operator
    # ======================================================

    @property
    def phi_operator(self):

        return np.diag(self.phi)

    # ======================================================
    # Phase Squared
    # ======================================================

    @property
    def phi_squared(self):

        return self.phi_operator @ self.phi_operator

    # ======================================================
    # Cos(phi)
    # ======================================================

    @property
    def cos_phi(self):

        return np.diag(
            np.cos(self.phi)
        )

    # ======================================================
    # Sin(phi)
    # ======================================================

    @property
    def sin_phi(self):

        return np.diag(
            np.sin(self.phi)
        )

    # ======================================================
    # First Derivative
    # ======================================================

    @property
    def first_derivative(self):

        D = np.zeros(
            (self.cutoff, self.cutoff)
        )

        for i in range(1, self.cutoff - 1):

            D[i, i - 1] = -0.5

            D[i, i + 1] = 0.5

        # Forward difference

        D[0, 0] = -1
        D[0, 1] = 1

        # Backward difference

        D[-1, -2] = -1
        D[-1, -1] = 1

        return D / self.dphi

    # ======================================================
    # Charge Operator
    # ======================================================

    @property
    def charge_operator(self):

        return -1j * self.first_derivative

    # ======================================================
    # Charge Squared
    # ======================================================

    @property
    def charge_squared(self):

        n = self.charge_operator

        return n @ n

    # ======================================================
    # Second Derivative
    # ======================================================

    @property
    def second_derivative(self):

        D2 = np.zeros(
            (self.cutoff, self.cutoff)
        )

        for i in range(1, self.cutoff - 1):

            D2[i, i] = -2

            D2[i, i - 1] = 1

            D2[i, i + 1] = 1

        D2[0, 0] = -2
        D2[0, 1] = 1

        D2[-1, -1] = -2
        D2[-1, -2] = 1

        return D2 / (self.dphi ** 2)

    # ======================================================
    # Number of Basis States
    # ======================================================

    @property
    def dimension(self):

        return self.cutoff

    # ======================================================
    # Information
    # ======================================================

    def summary(self):

        print("=" * 60)

        print("Quantum Operator Basis")

        print("=" * 60)

        print(f"Dimension : {self.cutoff}")

        print(f"Phase Range : ±{self.phi_max:.2f}")

        print(f"dφ : {self.dphi:.5f}")

        print("=" * 60)