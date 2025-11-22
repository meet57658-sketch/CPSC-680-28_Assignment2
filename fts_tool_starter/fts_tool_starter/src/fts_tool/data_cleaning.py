"""Data cleaning utilities for the FTS tool starter app."""

import pandas as pd


def clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """Clean a raw transactions dataframe.

    This is intentionally simple and meant as a starting point for the assignment.

    Parameters
    ----------
    df:
        Raw transactions dataframe.

    Returns
    -------
    pandas.DataFrame
        Cleaned dataframe.
    """
    df = df.copy()
    # Example: drop rows with all NaNs
    df = df.dropna(how="all")
    return df
