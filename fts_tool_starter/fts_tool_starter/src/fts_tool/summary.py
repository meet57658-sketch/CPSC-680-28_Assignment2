# src/summary_functions.py
"""
Summary functions returning data objects (not visuals) so they are reusable.
"""

import pandas as pd

def total_income_expense(df: pd.DataFrame, amount_col='amount', type_col='type'):
    """
    Determine totals for income and expense.
    - If type_col exists and uses 'credit'/'debit' (or income/expense), use it.
    - Otherwise sum positive/negative values.
    Returns dict: {'income': float, 'expense': float}
    """
    s = df.copy()
    income = 0.0
    expense = 0.0
    if type_col and type_col in s.columns:
        typ = s[type_col].astype(str).str.lower()
        income = s.loc[typ.isin(['credit', 'income']), amount_col].sum()
        expense = s.loc[typ.isin(['debit', 'expense']), amount_col].sum()
    else:
        # fallback by sign
        income = s.loc[s[amount_col] > 0, amount_col].sum()
        expense = s.loc[s[amount_col] < 0, amount_col].sum()
    return {'income': float(income), 'expense': float(expense)}

def category_spending(df: pd.DataFrame, category_col='category', amount_col='amount', top_n=10):
    """
    Return a pandas Series of top N categories by spending (descending).
    If expenses coded as negative, convert to positive totals for ranking.
    """
    if category_col not in df.columns:
        raise ValueError("Category column not found")
    grp = df.groupby(category_col)[amount_col].sum()
    # convert negative to positive for spending ranking if needed
    grp = grp.apply(lambda x: -x if x < 0 else x)
    return grp.sort_values(ascending=False).head(top_n)

def monthly_summary(df: pd.DataFrame, date_col='date', amount_col='amount'):
    """
    Return a DataFrame with columns ['year_month', 'total'] where year_month is 'YYYY-MM'
    """
    if date_col not in df.columns:
        raise ValueError("Date column not found")
    s = df.copy()
    s[date_col] = pd.to_datetime(s[date_col], errors='coerce')
    s = s.dropna(subset=[date_col])
    s['year_month'] = s[date_col].dt.to_period('M').astype(str)
    return s.groupby('year_month')[amount_col].sum().reset_index().rename(columns={amount_col: 'total'})
