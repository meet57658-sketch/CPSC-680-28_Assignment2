"""Analytics helpers for the FTS tool starter app."""

import pandas as pd


def compute_summary_stats(df: pd.DataFrame) -> dict:
    """Compute basic summary statistics from transaction data.

    Parameters
    ----------
    df:
        Cleaned transactions dataframe.

    Returns
    -------
    dict
        Dictionary with keys like 'total_income', 'total_expenses', 'net_balance'.
    """
    total_income = df.loc[df['amount'] > 0, 'amount'].sum()
    total_expenses = df.loc[df['amount'] < 0, 'amount'].sum()
    net_balance = total_income + total_expenses

    return {
        "total_income": float(total_income),
        "total_expenses": float(total_expenses),
        "net_balance": float(net_balance),
    }
