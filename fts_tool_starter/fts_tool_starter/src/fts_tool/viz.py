"""Visualization helpers for the FTS tool starter app."""

import pandas as pd
import matplotlib.pyplot as plt


def plot_spending_by_category(df: pd.DataFrame, category_col: str = "category") -> None:
    """Plot total (negative) spending by category as a bar chart.

    Parameters
    ----------
    df:
        Cleaned transactions dataframe.
    category_col:
        Column with category labels (default: 'category').
    """
    if category_col not in df.columns:
        raise KeyError(f"Column '{category_col}' not found in dataframe")

    grouped = df[df["amount"] < 0].groupby(category_col)["amount"].sum().sort_values()
    ax = grouped.plot(kind="bar")
    ax.set_title("Spending by Category")
    ax.set_ylabel("Total amount")
    plt.tight_layout()
    plt.show()
