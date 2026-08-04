"""
hamiltonian.py
==============

Construction of the Fluxonium Hamiltonian.

Author: Rihan K
"""

from __future__ import annotations

import numpy as np

from src.fluxonium import FluxoniumQubit
from src.operators import Operators


class FluxoniumHamiltonian:
    """
    Construct the Fluxonium Hamiltonian matrix.
    """

    def __init__(
        self,
        qubit: FluxoniumQubit,
        cutoff: int = 120,
    ):
        self.qubit = qubit
        self.cutoff = cutoff
        self.ops = Operators(cutoff)

    # -------------------------------------------------------

    def matrix(self, flux=None):
        """
        Construct the Fluxonium Hamiltonian.

        Parameters
        ----------
        flux : float, optional
            External magnetic flux (Φ/Φ₀).
            If None, uses self.qubit.flux.
        """

        if flux is None:
            flux = self.qubit.flux

        phi = self.ops.phi_operator
        n2 = self.ops.charge_squared

        phi_ext = 2 * np.pi * flux

        delta_phi = phi - phi_ext * self.ops.I

        H = (
            4 * self.qubit.EC * n2
            + 0.5 * self.qubit.EL * (delta_phi @ delta_phi)
            - self.qubit.EJ * self.ops.cos_phi
        )

        return H
    # -------------------------------------------------------

    def eigenvalues(self, flux=None):

        H = self.matrix(flux)

        values = np.linalg.eigh(H)[0]

        return values

    # -------------------------------------------------------

def eigenvectors(self, flux=None):

    H = self.matrix(flux)

    values, vectors = np.linalg.eigh(H)

    return values, vectors