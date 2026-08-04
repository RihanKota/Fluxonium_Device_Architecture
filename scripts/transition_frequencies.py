"""
transition_frequencies.py

Compute microwave transition frequencies.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from src.fluxonium import FluxoniumQubit
from src.hamiltonian import FluxoniumHamiltonian
from src.plotting import transition_plot
from src.utils import save_dataframe


def main():

    qubit = FluxoniumQubit()

    H = FluxoniumHamiltonian(qubit)

    flux = np.linspace(0, 1, 101)

    transitions = []

    for phi in flux:

        energies = H.eigenvalues(flux=phi)

        transitions.append([
            energies[1] - energies[0],
            energies[2] - energies[1],
            energies[3] - energies[2],
            energies[4] - energies[3],
        ])

    transitions = np.array(transitions)

    df = pd.DataFrame({
        "Flux": flux,
        "f01": transitions[:, 0],
        "f12": transitions[:, 1],
        "f23": transitions[:, 2],
        "f34": transitions[:, 3],
    })

    save_dataframe(
        df,
        "transition_frequencies.csv",
    )

    transition_plot(
        flux,
        transitions,
        ["f01", "f12", "f23", "f34"],
    )

    print("Transition frequencies generated.")


if __name__ == "__main__":
    main()