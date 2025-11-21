"""Data loading utilities for the FTS tool starter app."""

import pandas as pd


def load_transactions(path: str) -> pd.DataFrame:
    """Load transaction data from a CSV file.

    Parameters
    ----------
    path:
        Path to the CSV file.

    Returns
    -------
    pandas.DataFrame
        Raw transaction data.
    """
    return pd.read_csv(path)
