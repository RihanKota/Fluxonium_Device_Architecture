"""
utils.py
========

General utility functions for the Fluxonium research project.

Author: Rihan K
Project: Engineering Long-Coherence Fluxonium Qubits

This module contains reusable helper functions for:

- File management
- Directory creation
- Saving CSV files
- Saving NumPy arrays
- Logging
- Timing
- Parameter validation
- JSON export

Every simulation script should import utilities from this file
instead of re-implementing them.
"""

from __future__ import annotations

import json
import logging
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd


# =============================================================================
# Project Directories
# =============================================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RESULTS_DIR = PROJECT_ROOT / "results"

FIGURES_DIR = RESULTS_DIR / "figures"

CSV_DIR = RESULTS_DIR / "csv"

TABLE_DIR = RESULTS_DIR / "tables"

REPORT_DIR = RESULTS_DIR / "reports"


# =============================================================================
# Directory Utilities
# =============================================================================

def create_directories() -> None:
    """
    Create all project output directories if they do not exist.
    """

    for directory in (
        RESULTS_DIR,
        FIGURES_DIR,
        CSV_DIR,
        TABLE_DIR,
        REPORT_DIR,
    ):
        directory.mkdir(parents=True, exist_ok=True)


# =============================================================================
# Logging
# =============================================================================

def setup_logger(name: str) -> logging.Logger:
    """
    Create a simple console logger.

    Parameters
    ----------
    name : str

    Returns
    -------
    logging.Logger
    """

    logger = logging.getLogger(name)

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "[%(levelname)s] %(message)s"
        )

        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger


# =============================================================================
# Timing Decorator
# =============================================================================

def timer(func):
    """
    Measure execution time of any function.
    """

    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        print(f"{func.__name__} completed in {end-start:.3f} s")

        return result

    return wrapper


# =============================================================================
# CSV Utilities
# =============================================================================

def save_dataframe(
    dataframe: pd.DataFrame,
    filename: str,
) -> Path:
    """
    Save a pandas DataFrame.

    Returns
    -------
    pathlib.Path
        Saved file location.
    """

    create_directories()

    filepath = CSV_DIR / filename

    dataframe.to_csv(filepath, index=False)

    return filepath


# =============================================================================
# NumPy Utilities
# =============================================================================

def save_numpy(
    array: np.ndarray,
    filename: str,
) -> Path:
    """
    Save NumPy array.

    Returns
    -------
    pathlib.Path
    """

    create_directories()

    filepath = CSV_DIR / filename

    np.savetxt(filepath, array, delimiter=",")

    return filepath


# =============================================================================
# JSON Utilities
# =============================================================================

def save_json(
    dictionary: dict,
    filename: str,
) -> Path:
    """
    Save dictionary as JSON.
    """

    create_directories()

    filepath = REPORT_DIR / filename

    with open(filepath, "w") as file:

        json.dump(dictionary, file, indent=4)

    return filepath


# =============================================================================
# Parameter Validation
# =============================================================================

def validate_positive(
    value: float,
    name: str,
) -> None:
    """
    Ensure parameter is positive.
    """

    if value <= 0:

        raise ValueError(
            f"{name} must be positive."
        )


# =============================================================================
# Printing Utilities
# =============================================================================

def print_header(title: str) -> None:
    """
    Print formatted section header.
    """

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def print_subheader(title: str) -> None:
    """
    Print subsection.
    """

    print("\n" + "-" * 70)
    print(title)
    print("-" * 70)


# =============================================================================
# Data Summary
# =============================================================================

def summarize_array(
    array: np.ndarray,
) -> dict:
    """
    Return descriptive statistics.
    """

    return {
        "minimum": float(np.min(array)),
        "maximum": float(np.max(array)),
        "mean": float(np.mean(array)),
        "std": float(np.std(array)),
    }


# =============================================================================
# File Existence
# =============================================================================

def ensure_exists(path: Path) -> None:
    """
    Verify file exists.
    """

    if not path.exists():

        raise FileNotFoundError(path)


# =============================================================================
# Environment Information
# =============================================================================

def system_info() -> dict:
    """
    Return simple execution environment information.
    """

    return {

        "Operating System": os.name,

        "Current Directory": str(PROJECT_ROOT),

        "NumPy Version": np.__version__,

        "Pandas Version": pd.__version__,
    }


# =============================================================================
# End of File
# =============================================================================