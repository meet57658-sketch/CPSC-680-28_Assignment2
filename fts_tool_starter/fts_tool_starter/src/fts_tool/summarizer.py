"""High-level summarization for the FTS tool starter app."""

import pandas as pd
from .analytics import compute_summary_stats


def summarize_account(df: pd.DataFrame) -> str:
    """Return a human‑readable text summary for an account.

    Parameters
    ----------
    df:
        Cleaned transaction dataframe.

    Returns
    -------
    str
        Text summary describing totals and net position.
    """
    stats = compute_summary_stats(df)
    lines = [
        f"Total income: {stats['total_income']:.2f}",
        f"Total expenses: {stats['total_expenses']:.2f}",
        f"Net balance: {stats['net_balance']:.2f}",
    ]
    return "\n".join(lines)
