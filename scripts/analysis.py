"""Recompute every README figure and chart from the supermarket sales data.

Run from the repo root:  python scripts/analysis.py
"""
import json
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

import vizstyle as vs

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "data" / "raw" / "supermarket_sales_q1_2019.csv", parse_dates=["Date"])
df["gi"] = df["gross income"]
# Fix: invoice 315-22-5665 reads "Work" in the Worked Data sheet but
# "Home and lifestyle" in the Original Data sheet (accidental edit).
fixed = df["Product line"].eq("Work")
df.loc[fixed, "Product line"] = "Home and lifestyle"

tot_gi, tot_sales = df.gi.sum(), df.Total.sum()
share = lambda col: (df.groupby(col).gi.sum() / tot_gi * 100).round(1).to_dict()
gsum = lambda col: df.groupby(col).gi.sum().round(2).to_dict()
m = {
    "transactions": len(df),
    "rows_fixed_product_line": int(fixed.sum()),
    "period": f"{df.Date.min():%Y-%m-%d} to {df.Date.max():%Y-%m-%d}",
    "total_sales_incl_tax": round(tot_sales, 2),
    "total_cogs": round(df.cogs.sum(), 2),
    "total_gross_income": round(tot_gi, 2),
    "gross_margin_pct": round(df["gross margin percentage"].mean(), 2),
    "gross_income_equals_tax_column": bool((df.gi - df["Tax 5%"]).abs().max() < 1e-6),
    "avg_basket": round(df.Total.mean(), 2),
    "avg_rating": round(df.Rating.mean(), 2),
    "corr_rating_gross_income": round(df.Rating.corr(df.gi), 3),
    "gi_by_branch": gsum("Branch"), "gi_share_by_branch": share("Branch"),
    "city_by_branch": df.groupby("Branch").City.first().to_dict(),
    "gi_by_customer_type": gsum("Customer type"), "gi_share_by_customer_type": share("Customer type"),
    "gi_by_gender": gsum("Gender"), "gi_share_by_gender": share("Gender"),
    "gi_by_product_line": gsum("Product line"),
    "gi_by_payment": gsum("Payment"),
    "gi_by_month": {f"{k:%Y-%m}": round(v, 2) for k, v in df.groupby(df.Date.dt.to_period("M").dt.to_timestamp()).gi.sum().items()},
    "gi_by_weekday": gsum("Week day"),
    "transactions_by_weekday": df["Week day"].value_counts().to_dict(),
    "avg_basket_by_customer_type": df.groupby("Customer type").Total.mean().round(2).to_dict(),
    "avg_basket_by_gender": df.groupby("Gender").Total.mean().round(2).to_dict(),
}
(ROOT / "reports").mkdir(exist_ok=True)
(ROOT / "reports" / "metrics.json").write_text(json.dumps(m, indent=2, default=str))

money = lambda v: f"${v:,.0f}"
# Branch
b = df.groupby("Branch").gi.sum()
labels = [f"{k} ({m['city_by_branch'][k]})" for k in b.index]
fig, ax = plt.subplots(figsize=(8.5, 3.2))
vs.hbar(ax, labels, list(b.values), highlight={labels[list(b.index).index(b.idxmax())]},
        fmt=money, xfmt=vs.money, title="The three branches earn almost the same",
        sub="Gross income by branch, Jan–Mar 2019 (Branch C leads by 4%)")
vs.save(fig, IMG / "gross_income_by_branch.png")

# Product line
p = df.groupby("Product line").gi.sum()
fig, ax = plt.subplots(figsize=(8.5, 3.8))
vs.hbar(ax, list(p.index), list(p.values), highlight={p.idxmax()}, fmt=money, xfmt=vs.money,
        title="Food & beverages is the top product line",
        sub="Gross income by product line, Jan–Mar 2019")
vs.save(fig, IMG / "gross_income_by_product_line.png")

# Weekday
order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
w = df.groupby("Week day").gi.sum().reindex(order)
fig, ax = plt.subplots(figsize=(8.5, 4))
vs.vbar(ax, order, list(w.values), highlight={"Sat", "Tue"}, fmt=money, yfmt=vs.money,
        title="Saturday and Tuesday earn the most", sub="Gross income by day of week, Jan–Mar 2019")
vs.save(fig, IMG / "gross_income_by_weekday.png")

# Rating vs gross income
fig, ax = plt.subplots(figsize=(8.5, 4.2))
ax.scatter(df.Rating, df.gi, s=14, color=vs.ACCENT, alpha=0.45, linewidths=0)
ax.set_xlabel("Customer rating (1–10)")
ax.set_ylabel("Gross income per sale ($)")
ax.set_title("Ratings do not predict how much a sale earns")
vs.subtitle(ax, f"Each dot is one sale, Jan–Mar 2019 (correlation r = {m['corr_rating_gross_income']:.2f})")
vs.save(fig, IMG / "rating_vs_gross_income.png")
print(json.dumps(m, indent=1, default=str))
