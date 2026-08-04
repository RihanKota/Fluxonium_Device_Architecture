"""
flux_sweep.py
=============

Compute the Fluxonium energy spectrum versus external flux.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from src.fluxonium import FluxoniumQubit
from src.hamiltonian import FluxoniumHamiltonian
from src.plotting import flux_spectrum
from src.utils import save_dataframe


def main():

    qubit = FluxoniumQubit()

    H = FluxoniumHamiltonian(
        qubit,
        cutoff=120,
    )

    flux_values = np.linspace(
        0,
        1,
        101,
    )

    levels = 8

    spectrum = np.zeros(
        (len(flux_values), levels)
    )

    print()

    print("Running Flux Sweep...")

    for i, flux in enumerate(flux_values):

        eig = H.eigenvalues(flux=flux)

        spectrum[i] = eig[:levels]

    columns = ["Flux"]

    for i in range(levels):

        columns.append(f"E{i}")

    data = np.column_stack(
        (
            flux_values,
            spectrum,
        )
    )

    df = pd.DataFrame(
        data,
        columns=columns,
    )

    save_dataframe(
        df,
        "flux_sweep.csv",
    )

    flux_spectrum(
        flux_values,
        spectrum,
        filename="flux_spectrum",
    )

    print()

    print(df.head())

    print()

    print("Flux sweep completed.")


if __name__ == "__main__":

    main()