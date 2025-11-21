"""fts_tool package.

This package provides basic tools for:
- loading transaction data
- cleaning it
- doing simple analytics
- summarizing results
- visualizing key metrics
"""
from .data_loader import load_transactions
from .cleaner import clean_transactions
from .analytics import compute_summary_stats
from .summarizer import summarize_account
from .viz import plot_spending_by_category

__all__ = [
    "load_transactions",
    "clean_transactions",
    "compute_summary_stats",
    "summarize_account",
    "plot_spending_by_category",
]
