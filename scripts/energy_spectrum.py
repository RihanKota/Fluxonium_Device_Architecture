"""
energy_spectrum.py
==================

Compute and plot the lowest Fluxonium energy levels.

Author: Rihan K
"""

from __future__ import annotations

import pandas as pd

from src.fluxonium import FluxoniumQubit
from src.hamiltonian import FluxoniumHamiltonian
from src.plotting import energy_level_diagram
from src.utils import save_dataframe


def main():

    # ---------------------------------------------------------
    # Device
    # ---------------------------------------------------------

    qubit = FluxoniumQubit()

    # ---------------------------------------------------------
    # Hamiltonian
    # ---------------------------------------------------------

    H = FluxoniumHamiltonian(
        qubit,
        cutoff=120,
    )

    # ---------------------------------------------------------
    # Compute eigenvalues
    # ---------------------------------------------------------

    energies = H.eigenvalues()

    # Keep first 10 levels

    energies = energies[:10]

    # ---------------------------------------------------------
    # Save CSV
    # ---------------------------------------------------------

    df = pd.DataFrame({

        "Level": range(len(energies)),

        "Energy (GHz)": energies

    })

    save_dataframe(
        df,
        "energy_levels.csv"
    )

    # ---------------------------------------------------------
    # Plot
    # ---------------------------------------------------------

    energy_level_diagram(
        energies,
        filename="energy_levels"
    )

    print()

    print("Energy spectrum completed.")

    print(df)


if __name__ == "__main__":

    main()