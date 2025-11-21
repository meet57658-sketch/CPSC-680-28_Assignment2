"""Small demo script for the fts_tool_starter package."""

from pathlib import Path

from fts_tool import load_transactions, clean_transactions, compute_summary_stats, summarize_account


def main() -> None:
    data_path = Path(__file__).parent.parent / "example_transactions.csv"
    df_raw = load_transactions(data_path)
    df_clean = clean_transactions(df_raw)
    stats = compute_summary_stats(df_clean)
    print("Summary stats:", stats)
    print()
    print("Text summary:")
    print(summarize_account(df_clean))


if __name__ == "__main__":
    main()
