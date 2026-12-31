"""Generate the two charts used in the README."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from analysis import load, by, discount_regression, breakeven

INK = "#1f2933"
ACCENT = "#c0392b"
MUTED = "#7b8794"
GRID = "#e4e7eb"

plt.rcParams.update({
    "font.size": 10,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def chart_discount(df):
    bands, fit = discount_regression(df)
    x = bands.index.values * 100
    y = bands["margin_pct"].values
    be = breakeven(fit)

    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    xs = np.linspace(0, 32, 100)
    ax.plot(xs, fit.intercept + fit.slope * xs, color=MUTED, lw=1.2, ls="--",
            label=f"fit: margin = {fit.intercept:.1f} - {abs(fit.slope):.2f} x discount")
    ax.scatter(x, y, s=60, color=ACCENT, zorder=3, label="actual margin by discount band")
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(be, color=MUTED, lw=0.8, ls=":")
    ax.annotate(f"break even {be:.1f}%", xy=(be, 20), xytext=(be - 11.5, 22),
                color=MUTED, fontsize=9)

    for xi, yi in zip(x, y):
        ax.annotate(f"{yi:.1f}", (xi, yi), textcoords="offset points",
                    xytext=(0, 9), ha="center", fontsize=8.5, color=INK)

    ax.set_xlabel("Discount rate (%)")
    ax.set_ylabel("Profit margin (%)")
    ax.set_title("Every point of discount costs 1.09 points of margin",
                 loc="left", fontsize=12, fontweight="bold", pad=26)
    ax.text(0, 1.02, f"r squared {fit.rvalue ** 2:.4f}", transform=ax.transAxes,
            fontsize=9, color=MUTED, va="bottom")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    fig.tight_layout()
    fig.savefig("charts/discount_vs_margin.png", dpi=160)
    plt.close(fig)


def chart_months(df):
    m = by(df, "Month")
    m["avg_discount_pct"] = 100 * df.groupby("Month")["Discount"].mean()
    labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    colours = [ACCENT if i in (11, 12) else "#9aa5b1" for i in m.index]
    ax.bar(labels, m["revenue"] / 1000, color=colours, width=0.68)
    ax.set_ylabel("Revenue ($000)")
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)

    ax2 = ax.twinx()
    ax2.plot(labels, m["margin_pct"], color=INK, lw=1.6, marker="o", ms=4)
    ax2.set_ylabel("Profit margin (%)")
    ax2.set_ylim(0, 32)
    ax2.grid(False)

    for s in ("top",):
        ax.spines[s].set_visible(False)
        ax2.spines[s].set_visible(False)

    ax.set_title("The biggest trading month is the worst for margin",
                 loc="left", fontsize=12, fontweight="bold", pad=26)
    ax.text(0, 1.02, "bars: revenue    line: margin", transform=ax.transAxes,
            fontsize=9, color=MUTED, va="bottom")
    ax2.annotate("Nov 16.6%", xy=(10, 16.57), xytext=(8.0, 7.5), fontsize=9,
                 color=ACCENT, arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1))
    fig.tight_layout()
    fig.savefig("charts/monthly_revenue_margin.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    import os
    os.makedirs("charts", exist_ok=True)
    df = load()
    chart_discount(df)
    chart_months(df)
    print("charts written")
