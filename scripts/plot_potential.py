"""
plot_potential.py
=================

Generate the Fluxonium potential energy landscape.

Author: Rihan K
Project: Engineering Long-Coherence Fluxonium Qubits
"""

from __future__ import annotations

import pandas as pd

from src.fluxonium import FluxoniumQubit
from src.plotting import potential
from src.utils import save_dataframe


def main():

    # ---------------------------------------------------------
    # Create default Fluxonium device
    # ---------------------------------------------------------

    qubit = FluxoniumQubit()

    # ---------------------------------------------------------
    # Generate phase grid
    # ---------------------------------------------------------

    phi = qubit.phase_grid()

    # ---------------------------------------------------------
    # Compute potential
    # ---------------------------------------------------------

    U = qubit.potential(phi)

    # ---------------------------------------------------------
    # Save numerical data
    # ---------------------------------------------------------

    df = pd.DataFrame({

        "Phase (rad)": phi,

        "Potential (GHz)": U

    })

    save_dataframe(
        df,
        "potential_data.csv"
    )

    # ---------------------------------------------------------
    # Generate figure
    # ---------------------------------------------------------

    potential(
        phi,
        U,
        filename="fluxonium_potential"
    )

    print()

    print("Potential simulation completed.")

    print("CSV saved.")

    print("Figure saved.")


if __name__ == "__main__":

    main()