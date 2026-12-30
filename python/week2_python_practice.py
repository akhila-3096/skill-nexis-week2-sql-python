"""
Skill Nexis Data Analyst Internship - Week 2: Python for Data Analysis
Student : Akhila Suda
Dataset : Global Superstore orders (data/global_superstore_orders.csv)

Practice questions answered:
  Q1. Load CSV using Pandas and display basic info.
  Q2. Handle missing values and duplicates using Pandas.
  Q3. Group data by category and find total revenue.
  Q4. Sort data by multiple columns using Python.
  Q5. Create correlation matrix for numerical columns.

Run:  python python/week2_python_practice.py   (from the project folder)
Outputs are saved into the outputs/ folder.
"""
from pathlib import Path

import pandas as pd

PROJECT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT / "data" / "global_superstore_orders.csv"
OUTPUTS = PROJECT / "outputs"
OUTPUTS.mkdir(parents=True, exist_ok=True)


def q1_load_and_basic_info() -> pd.DataFrame:
    print("=" * 78)
    print("Q1. Load CSV using Pandas and display basic info")
    print("=" * 78)
    df = pd.read_csv(DATA_FILE, parse_dates=["Order Date", "Ship Date"])
    print(f"Rows x Columns : {df.shape[0]:,} x {df.shape[1]}")
    print(f"Columns        : {list(df.columns)}")
    print("\nData types:")
    print(df.dtypes.to_string())
    print("\nFirst 5 rows:")
    print(df.head().to_string())
    print("\nSummary statistics (numerical columns):")
    print(df.describe().round(2).to_string())
    print(f"\nTotal revenue (Sales) : ${df['Sales'].sum():,.2f}")
    print(f"Total profit          : ${df['Profit'].sum():,.2f}")
    print(f"Date range            : {df['Order Date'].min().date()} to "
          f"{df['Order Date'].max().date()}")
    return df


def q2_missing_and_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    print("\n" + "=" * 78)
    print("Q2. Handle missing values and duplicates using Pandas")
    print("=" * 78)
    missing = df.isna().sum()
    print("Missing values per column (only columns that have any):")
    print(missing[missing > 0].to_string() if missing.sum() else "  None found.")
    print(f"Total missing cells   : {int(missing.sum()):,}")
    print(f"Duplicate rows        : {int(df.duplicated().sum()):,}")
    print(f"Duplicate Row IDs     : {int(df.duplicated('Row ID').sum()):,}")

    cleaned = df.copy()
    # Postal Code has 'Not Available' text for non-US orders -> treat as missing
    cleaned["Postal Code"] = cleaned["Postal Code"].replace("Not Available", pd.NA)
    postal_missing = int(cleaned["Postal Code"].isna().sum())
    cleaned["Postal Code"] = cleaned["Postal Code"].fillna("Unknown")

    before = len(cleaned)
    cleaned = cleaned.drop_duplicates()
    cleaned = cleaned.dropna(subset=["Order ID", "Customer Name", "Sales", "Profit"])
    print(f"\n'Not Available' postal codes filled with 'Unknown' : {postal_missing:,}")
    print(f"Rows before cleaning : {before:,}")
    print(f"Rows after cleaning  : {len(cleaned):,}")
    print(f"Missing values left  : {int(cleaned.isna().sum().sum()):,}")

    summary = pd.DataFrame(
        {
            "check": [
                "Rows before cleaning",
                "Rows after cleaning",
                "Duplicate rows removed",
                "Missing cells before cleaning",
                "'Not Available' postal codes filled",
                "Missing cells after cleaning",
            ],
            "value": [
                before,
                len(cleaned),
                before - len(cleaned),
                int(missing.sum()),
                postal_missing,
                int(cleaned.isna().sum().sum()),
            ],
        }
    )
    summary.to_csv(OUTPUTS / "cleaned_data_summary.csv", index=False)
    print(f"Saved: outputs/cleaned_data_summary.csv")
    return cleaned


def q3_category_revenue(df: pd.DataFrame) -> pd.DataFrame:
    print("\n" + "=" * 78)
    print("Q3. Group data by category and find total revenue")
    print("=" * 78)
    category = (
        df.groupby("Category")
        .agg(
            orders=("Order ID", "nunique"),
            order_lines=("Order ID", "count"),
            quantity_sold=("Quantity", "sum"),
            total_revenue=("Sales", "sum"),
            total_profit=("Profit", "sum"),
            avg_line_value=("Sales", "mean"),
        )
        .round(2)
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )
    category["revenue_share_%"] = (
        category["total_revenue"] / category["total_revenue"].sum() * 100
    ).round(2)
    print(category.to_string(index=False))
    print(f"\nTotal revenue (all categories): ${category['total_revenue'].sum():,.2f}")
    category.to_csv(OUTPUTS / "category_revenue.csv", index=False)
    print("Saved: outputs/category_revenue.csv")
    return category


def q4_sort_multiple_columns(df: pd.DataFrame) -> None:
    print("\n" + "=" * 78)
    print("Q4. Sort data by multiple columns using Python")
    print("=" * 78)
    # Sort by Category (A-Z), then Sales (high to low), then Profit (high to low)
    sorted_df = df.sort_values(
        by=["Category", "Sales", "Profit"], ascending=[True, False, False]
    )
    cols = ["Order ID", "Category", "Sub-Category", "Product Name",
            "Customer Name", "Sales", "Profit"]
    print("Sorted by Category (asc), Sales (desc), Profit (desc) - top 10:")
    print(sorted_df[cols].head(10).to_string(index=False))

    # Second example: top customers sorted by revenue, then profit
    customers = (
        df.groupby(["Customer ID", "Customer Name", "Segment"], as_index=False)
        .agg(orders=("Order ID", "nunique"),
             total_revenue=("Sales", "sum"),
             total_profit=("Profit", "sum"))
        .sort_values(by=["total_revenue", "total_profit"], ascending=[False, False])
        .round(2)
    )
    print("\nTop 10 customers (sorted by revenue desc, then profit desc):")
    print(customers.head(10).to_string(index=False))
    customers.head(10).to_csv(OUTPUTS / "top10_customers.csv", index=False)
    sorted_df[cols].head(100).to_csv(OUTPUTS / "sorted_orders_top100.csv", index=False)
    print("Saved: outputs/top10_customers.csv, outputs/sorted_orders_top100.csv")


def q5_correlation_matrix(df: pd.DataFrame) -> None:
    print("\n" + "=" * 78)
    print("Q5. Create correlation matrix for numerical columns")
    print("=" * 78)
    numeric = df[["Sales", "Quantity", "Discount", "Profit", "Shipping Cost"]]
    corr = numeric.corr().round(3)
    print(corr.to_string())
    print("\nReading the matrix:")
    print(f"  Sales vs Profit        : {corr.loc['Sales', 'Profit']:.3f} "
          "(higher sales -> higher profit)")
    print(f"  Sales vs Shipping Cost : {corr.loc['Sales', 'Shipping Cost']:.3f}")
    print(f"  Discount vs Profit     : {corr.loc['Discount', 'Profit']:.3f} "
          "(higher discount -> lower profit)")
    print(f"  Quantity vs Sales      : {corr.loc['Quantity', 'Sales']:.3f}")
    corr.to_csv(OUTPUTS / "correlation_matrix.csv")
    print("Saved: outputs/correlation_matrix.csv")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(7, 5.5))
        image = ax.imshow(corr, cmap="RdYlGn", vmin=-1, vmax=1)
        ax.set_xticks(range(len(corr.columns)), corr.columns, rotation=30, ha="left")
        ax.set_yticks(range(len(corr.index)), corr.index)
        for i in range(len(corr.index)):
            for j in range(len(corr.columns)):
                ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center",
                        fontsize=10)
        ax.set_title("Correlation Matrix - Global Superstore\n"
                     "Skill Nexis Week 2 (Python for Data Analysis)")
        fig.colorbar(image, ax=ax, shrink=0.85)
        fig.tight_layout()
        fig.savefig(OUTPUTS / "correlation_heatmap.png", dpi=150)
        plt.close(fig)
        print("Saved: outputs/correlation_heatmap.png")
    except ImportError:
        print("matplotlib not available - heatmap skipped.")


def main() -> None:
    df = q1_load_and_basic_info()
    cleaned = q2_missing_and_duplicates(df)
    q3_category_revenue(cleaned)
    q4_sort_multiple_columns(cleaned)
    q5_correlation_matrix(cleaned)
    print("\nAll 5 practice questions completed successfully.")


if __name__ == "__main__":
    main()
