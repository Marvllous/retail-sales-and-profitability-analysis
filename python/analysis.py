"""
Crestline Retail Co: reproducing a Tableau analysis in pandas.

The original analysis was built in Tableau. This script rebuilds the same
measures in pandas and checks each published figure against the recomputed
value, then extends the work with a regression the dashboard could not produce.

Run: python analysis.py
"""

from pathlib import Path

import pandas as pd
import numpy as np
from scipy import stats

FILENAME = "retail_sales_dataset.xlsx"


def find_data():
    """Locate the dataset whether it sits in this folder, ./data, or the repo root."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "data" / FILENAME, here / FILENAME,
                      here.parent / FILENAME, here.parent / "data" / FILENAME):
        if candidate.exists():
            return candidate
    raise FileNotFoundError(
        f"{FILENAME} not found. Looked in {here}, {here / 'data'} and {here.parent}."
    )


DATA = find_data()


def load():
    """Read the sales data and build the measure layer.

    Revenue is gross, before discount, which is how the Tableau workbook
    defines it. Net revenue is carried alongside so the difference is explicit
    rather than hidden inside one 'Sales' column.
    """
    df = pd.read_excel(DATA, sheet_name="Sales Data")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month

    df["Revenue"] = df["Unit Price"] * df["Quantity"]      # gross
    df["Net Revenue"] = df["Sales"]                        # after discount
    df["Discount Amount"] = df["Revenue"] * df["Discount"]
    df["Cost"] = df["Unit Cost"] * df["Quantity"]
    df["Profit"] = df["Net Revenue"] - df["Cost"]
    return df


def margin(frame, revenue_col="Revenue"):
    """Profit as a percentage of revenue."""
    return 100 * frame["Profit"].sum() / frame[revenue_col].sum()


def by(df, keys):
    """Revenue, profit and margin grouped by one or more columns."""
    g = df.groupby(keys).agg(
        revenue=("Revenue", "sum"),
        profit=("Profit", "sum"),
        quantity=("Quantity", "sum"),
    )
    g["margin_pct"] = 100 * g["profit"] / g["revenue"]
    g["revenue_share_pct"] = 100 * g["revenue"] / df["Revenue"].sum()
    return g


# ---------------------------------------------------------------------------
# Verification against the published Tableau figures
# ---------------------------------------------------------------------------

def verify(df):
    """Recompute every figure published from the Tableau work and compare.

    A reproduction that does not check itself is not a reproduction. Each
    tolerance is set to the precision the figure was originally quoted at.
    """
    years = by(df, "Year")
    subcat = by(df, "Sub-Category")
    bands = by(df, "Discount")
    months = by(df, "Month")

    checks = [
        ("Orders",                     2000,       df["Order ID"].nunique(),                        0),
        ("Line items",                 4965,       len(df),                                         0),
        ("Total revenue (gross)",      988237.75,  df["Revenue"].sum(),                             0.01),
        ("Total discount given",       82670.70,   df["Discount Amount"].sum(),                     0.01),
        ("Discount as % of profit",    37.0,       100 * df["Discount Amount"].sum() / df["Profit"].sum(), 0.1),
        ("Revenue growth 2023-2025 %", 33.6,       100 * (years.revenue.iloc[-1] / years.revenue.iloc[0] - 1), 0.05),
        ("Margin change 2023-2025 pp", 0.22,       years.margin_pct.iloc[-1] - years.margin_pct.iloc[0],       0.005),
        ("Laptops & Tablets margin %", 7.57,       subcat.loc["Laptops & Tablets", "margin_pct"],   0.005),
        ("Phones margin %",            11.89,      subcat.loc["Phones", "margin_pct"],              0.005),
        ("Accessories margin %",       47.50,      subcat.loc["Accessories", "margin_pct"],         0.005),
        ("Margin at 0% discount",      31.58,      bands.loc[0.00, "margin_pct"],                   0.005),
        ("Margin at 30% discount",     -0.40,      bands.loc[0.30, "margin_pct"],                   0.005),
        ("November margin %",          16.57,      months.loc[11, "margin_pct"],                    0.005),
        ("September margin %",         24.31,      months.loc[9, "margin_pct"],                     0.005),
    ]

    rows = []
    for name, published, recomputed, tol in checks:
        ok = abs(published - recomputed) <= tol
        rows.append({
            "figure": name,
            "published": published,
            "recomputed": round(float(recomputed), 2),
            "result": "PASS" if ok else "FAIL",
        })
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# The extension: how much margin does a point of discount actually cost?
# ---------------------------------------------------------------------------

def discount_regression(df):
    """Regress margin on discount rate across the seven discount bands.

    The Tableau dashboard showed margin falling as discount rises. It could not
    say how fast. A slope near -1 would mean margin is given away roughly point
    for point with discount, which is a much stronger claim than 'it falls'.
    """
    bands = by(df, "Discount")
    x = bands.index.values * 100          # discount rate, percentage points
    y = bands["margin_pct"].values        # margin, percentage points
    fit = stats.linregress(x, y)
    return bands, fit


def breakeven(fit):
    """Discount rate at which margin reaches zero, from the fitted line."""
    return -fit.intercept / fit.slope


def main():
    df = load()

    print("=" * 72)
    print("CRESTLINE RETAIL CO: TABLEAU ANALYSIS REPRODUCED IN PANDAS")
    print("=" * 72)
    print(f"\n{len(df):,} line items across {df['Order ID'].nunique():,} orders, "
          f"{df['Year'].min()} to {df['Year'].max()}\n")

    print("-" * 72)
    print("VERIFICATION AGAINST PUBLISHED TABLEAU FIGURES")
    print("-" * 72)
    v = verify(df)
    print(v.to_string(index=False))
    failures = (v["result"] == "FAIL").sum()
    print(f"\n{len(v) - failures} of {len(v)} figures reproduce. {failures} fail.\n")

    print("-" * 72)
    print("REVENUE BASIS")
    print("-" * 72)
    print(f"Gross revenue (Tableau measure) : ${df['Revenue'].sum():,.2f}")
    print(f"Discount given                  : ${df['Discount Amount'].sum():,.2f}")
    print(f"Net revenue                     : ${df['Net Revenue'].sum():,.2f}")
    print(f"Profit                          : ${df['Profit'].sum():,.2f}")
    print(f"Margin on gross                 : {margin(df):.2f}%")
    print(f"Margin on net                   : {margin(df, 'Net Revenue'):.2f}%\n")

    print("-" * 72)
    print("EXTENSION: COST OF A POINT OF DISCOUNT")
    print("-" * 72)
    bands, fit = discount_regression(df)
    print(bands[["revenue", "profit", "margin_pct"]].round(2).to_string())
    print(f"\nmargin = {fit.intercept:.2f} - {abs(fit.slope):.3f} x discount")
    print(f"  slope      {fit.slope:.3f} points of margin per point of discount")
    print(f"  r squared  {fit.rvalue ** 2:.4f}")
    print(f"  p value    {fit.pvalue:.2e}")
    print(f"  break even {breakeven(fit):.1f}% discount\n")

    print("-" * 72)
    print("WHERE THE MARGIN IS, AND WHERE THE REVENUE IS")
    print("-" * 72)
    s = by(df, "Sub-Category").sort_values("revenue", ascending=False)
    print(s[["revenue", "margin_pct", "revenue_share_pct"]].round(2).head(10).to_string())

    print("\n" + "-" * 72)
    print("TRADING MONTHS")
    print("-" * 72)
    m = by(df, "Month")
    m["avg_discount_pct"] = 100 * df.groupby("Month")["Discount"].mean()
    print(m[["revenue", "margin_pct", "avg_discount_pct"]].round(2).to_string())

    return df, v, fit


if __name__ == "__main__":
    main()
