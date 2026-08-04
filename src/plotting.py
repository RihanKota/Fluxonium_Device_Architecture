"""
plotting.py
===========

Publication-quality plotting utilities for the Fluxonium research project.

Author: Rihan K
Project: Engineering Long-Coherence Fluxonium Qubits

Features
--------
- Consistent plotting style
- Automatic figure saving
- Line plots
- Scatter plots
- Heatmaps
- Histograms
- Scientific formatting
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from src.constants import (
    FIGURE_WIDTH,
    FIGURE_HEIGHT,
    FIGURE_DPI,
    FONT_SIZE,
    TITLE_SIZE,
    LABEL_SIZE,
    TICK_SIZE,
    LINE_WIDTH,
    IMAGE_FORMAT,
    PRIMARY_COLOR,
    SECONDARY_COLOR,
    GRID_COLOR,
)

from src.utils import (
    FIGURES_DIR,
    create_directories,
)

# =============================================================================
# Global Plot Style
# =============================================================================

plt.rcParams.update({

    "figure.figsize": (FIGURE_WIDTH, FIGURE_HEIGHT),

    "figure.dpi": FIGURE_DPI,

    "font.size": FONT_SIZE,

    "axes.titlesize": TITLE_SIZE,

    "axes.labelsize": LABEL_SIZE,

    "xtick.labelsize": TICK_SIZE,

    "ytick.labelsize": TICK_SIZE,

    "axes.grid": True,

    "grid.alpha": 0.35,

    "grid.color": GRID_COLOR,

    "savefig.dpi": FIGURE_DPI,

    "savefig.bbox": "tight",

})


# =============================================================================
# Save Figure
# =============================================================================

def save_figure(
    filename: str,
) -> Path:
    """
    Save current figure.

    Parameters
    ----------
    filename : str

    Returns
    -------
    Path
    """

    create_directories()

    filepath = FIGURES_DIR / f"{filename}.{IMAGE_FORMAT}"

    plt.savefig(filepath)

    print(f"Saved figure -> {filepath}")

    return filepath


# =============================================================================
# Simple Line Plot
# =============================================================================

def line_plot(
    x,
    y,
    xlabel,
    ylabel,
    title,
    filename,
):
    """
    Create publication-quality line plot.
    """

    plt.figure()

    plt.plot(
        x,
        y,
        linewidth=LINE_WIDTH,
        color=PRIMARY_COLOR,
    )

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.title(title)

    save_figure(filename)

    plt.close()


# =============================================================================
# Multiple Line Plot
# =============================================================================

def multi_line_plot(
    x,
    y_list,
    labels,
    xlabel,
    ylabel,
    title,
    filename,
):

    plt.figure()

    colors = [
        PRIMARY_COLOR,
        SECONDARY_COLOR,
        "green",
        "purple",
        "black",
    ]

    for y, label, color in zip(
        y_list,
        labels,
        colors,
    ):

        plt.plot(
            x,
            y,
            linewidth=LINE_WIDTH,
            label=label,
            color=color,
        )

    plt.legend()

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.title(title)

    save_figure(filename)

    plt.close()


# =============================================================================
# Scatter Plot
# =============================================================================

def scatter_plot(
    x,
    y,
    xlabel,
    ylabel,
    title,
    filename,
):

    plt.figure()

    plt.scatter(
        x,
        y,
        s=40,
        color=SECONDARY_COLOR,
    )

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.title(title)

    save_figure(filename)

    plt.close()


# =============================================================================
# Histogram
# =============================================================================

def histogram(
    data,
    bins,
    xlabel,
    ylabel,
    title,
    filename,
):

    plt.figure()

    plt.hist(
        data,
        bins=bins,
        edgecolor="black",
    )

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.title(title)

    save_figure(filename)

    plt.close()


# =============================================================================
# Heatmap
# =============================================================================

def heatmap(
    matrix,
    xlabel,
    ylabel,
    title,
    filename,
):

    plt.figure()

    plt.imshow(
        matrix,
        origin="lower",
        aspect="auto",
        cmap="viridis",
    )

    plt.colorbar()

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.title(title)

    save_figure(filename)

    plt.close()


# =============================================================================
# Energy Level Plot
# =============================================================================

def energy_levels(
    energies,
    filename,
):
    """
    Plot energy levels.
    """

    plt.figure(figsize=(5, 6))

    for i, energy in enumerate(energies):

        plt.hlines(
            energy,
            0,
            1,
            linewidth=2.5,
        )

        plt.text(
            1.05,
            energy,
            f"E{i}",
            fontsize=11,
        )

    plt.xticks([])

    plt.ylabel("Energy (GHz)")

    plt.title("Fluxonium Energy Levels")

    save_figure(filename)

    plt.close()


# =============================================================================
# Potential Plot
# =============================================================================

def potential(
    phi,
    potential,
    filename,
):

    plt.figure()

    plt.plot(
        phi,
        potential,
        linewidth=LINE_WIDTH,
    )

    plt.xlabel(r"$\phi$")

    plt.ylabel(r"$U(\phi)$")

    plt.title("Fluxonium Potential")

    save_figure(filename)

    plt.close()


# =============================================================================
# Spectrum Plot
# =============================================================================

def spectrum(
    flux,
    levels,
    filename,
):
    """
    Plot transition spectrum.
    """

    plt.figure()

    for i in range(levels.shape[1]):

        plt.plot(
            flux,
            levels[:, i],
            linewidth=2,
        )

    plt.xlabel("External Flux ($\\Phi_{ext}/\\Phi_0$)")

    plt.ylabel("Energy (GHz)")

    plt.title("Fluxonium Spectrum")

    save_figure(filename)

    plt.close()


def energy_level_diagram(
    energies,
    filename,
    title="Fluxonium Energy Spectrum",
):
    """
    Plot discrete energy levels.

    Parameters
    ----------
    energies : array-like
        Eigenenergies in GHz.

    filename : str
        Output filename without extension.
    """

    plt.figure(figsize=(4, 7))

    for i, energy in enumerate(energies):

        plt.hlines(
            energy,
            xmin=0,
            xmax=1,
            linewidth=2.5,
            color=PRIMARY_COLOR,
        )

        plt.text(
            1.05,
            energy,
            f"$E_{i}$",
            va="center",
            fontsize=11,
        )

    plt.xticks([])

    plt.ylabel("Energy (GHz)")

    plt.title(title)

    plt.xlim(-0.2, 1.3)

    save_figure(filename)

    plt.close()

def flux_spectrum(
    flux,
    energies,
    filename="flux_spectrum",
):
    """
    Plot the Fluxonium spectrum versus external flux.
    """

    plt.figure(figsize=(8,6))

    for level in range(energies.shape[1]):

        plt.plot(
            flux,
            energies[:, level],
            lw=2,
            label=f"E{level}"
        )

    plt.xlabel("External Flux ($\\Phi/\\Phi_0$)")

    plt.ylabel("Energy (GHz)")

    plt.title("Fluxonium Energy Spectrum")

    plt.grid(True)

    plt.legend()

    save_figure(filename)

    plt.close()

def transition_plot(
    flux,
    transitions,
    labels,
    filename="transition_frequencies",
):
    """
    Plot transition frequencies vs external flux.
    """

    plt.figure(figsize=(8, 6))

    for i in range(transitions.shape[1]):
        plt.plot(
            flux,
            transitions[:, i],
            linewidth=2,
            label=labels[i],
        )

    plt.xlabel(r"External Flux ($\Phi/\Phi_0$)")
    plt.ylabel("Transition Frequency (GHz)")
    plt.title("Fluxonium Transition Frequencies")
    plt.grid(True)
    plt.legend()

    save_figure(filename)
    plt.close()
# =============================================================================
# End of File
# =============================================================================