"""
Railway_Gauges - Data Analytics Project
Analysis of Broad, Metre and Narrow gauge railway trends (1964-65 to 2012-13).

Modules: Pandas, NumPy, Matplotlib
All graphs are saved to the ./graphs folder.
"""

import os

import matplotlib
matplotlib.use("Agg")  # save figures without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "railway_gauges.csv")
GRAPHS_DIR = os.path.join(BASE_DIR, "graphs")
os.makedirs(GRAPHS_DIR, exist_ok=True)

GAUGES = ["Broad Gauge", "Metre Gauge", "Narrow Gauge"]
COLORS = {"Broad Gauge": "#1f77b4", "Metre Gauge": "#ff7f0e",
          "Narrow Gauge": "#2ca02c", "Total": "#444444"}


def save(fig, name):
    path = os.path.join(GRAPHS_DIR, name)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved graph -> graphs/{name}")


def header(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# Scenario 1: Basic Data Loading & Cleaning
# ---------------------------------------------------------------------------
header("Scenario 1: Basic Data Loading & Cleaning")

# 1. Load the dataset
df = pd.read_csv(DATA_FILE)

# 2. First 5 rows and column names
print("First 5 rows:\n", df.head())
print("\nColumn names:", list(df.columns))

# 3. Missing values -> replace with 0
print("\nMissing values per column:\n", df.isnull().sum())
df = df.fillna(0)

# 4. Convert gauge columns to numeric
num_cols = GAUGES + ["Total"]
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype("int64")
print("\nData types after conversion:\n", df.dtypes)

# Helper: numeric start year (e.g. "2001-02" -> 2001) for filtering
df["Start Year"] = df["Year"].str[:4].astype(int)

print("\nConclusion: Dataset loaded, no missing values remain, and all gauge "
      "columns are numeric. Data is ready for analysis.")


# ---------------------------------------------------------------------------
# Scenario 2: Simple Visualization
# ---------------------------------------------------------------------------
header("Scenario 2: Simple Visualization")

# 1. Extract Year and Total
total_df = df[["Year", "Total"]]

# 2-3. Line graph with title and labels
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(total_df["Year"], total_df["Total"], marker="o", color=COLORS["Total"])
ax.set_title("Growth of Total Railway Network Over Time")
ax.set_xlabel("Year")
ax.set_ylabel("Total Track Length")
ax.set_xticks(range(0, len(df), 3))
ax.set_xticklabels(df["Year"][::3], rotation=45)
ax.grid(alpha=0.3)
save(fig, "scenario2_total_tracks_line.png")

# 4. Trend
first, last = total_df["Total"].iloc[0], total_df["Total"].iloc[-1]
trend = "INCREASING" if last > first else "DECREASING"
slope = np.polyfit(np.arange(len(df)), df["Total"], 1)[0]
print(f"Total in {df['Year'].iloc[0]}: {first} | Total in {df['Year'].iloc[-1]}: {last}")
print(f"Change: {last - first:+d} ({(last - first) / first * 100:+.2f}%), "
      f"linear trend slope: {slope:+.2f} per year")
print(f"Conclusion: Comparing first and last year, the trend is {trend} (+4.3%), "
      "but growth is very slow - the network stays roughly flat between "
      f"{df['Total'].min()} and {df['Total'].max()}, with dips in the late 1990s "
      "and mid-2000s and a recovery to its highest value in 2012-13.")


# ---------------------------------------------------------------------------
# Scenario 3: Filtering + Bar Chart
# ---------------------------------------------------------------------------
header("Scenario 3: Filtering + Bar Chart")

# 1. Years after 2000 (i.e. 2001-02 onwards)
recent = df[df["Start Year"] > 2000]
# 2. Select gauge columns
recent_gauges = recent[["Year"] + GAUGES]
print(recent_gauges.to_string(index=False))

# 3-4. Grouped bar chart
x = np.arange(len(recent_gauges))
width = 0.27
fig, ax = plt.subplots(figsize=(12, 6))
for i, g in enumerate(GAUGES):
    ax.bar(x + (i - 1) * width, recent_gauges[g], width, label=g, color=COLORS[g])
ax.set_title("Gauge Comparison After 2000")
ax.set_xlabel("Year")
ax.set_ylabel("Track Length")
ax.set_xticks(x)
ax.set_xticklabels(recent_gauges["Year"], rotation=45)
ax.legend()
ax.grid(axis="y", alpha=0.3)
save(fig, "scenario3_gauges_after_2000_bar.png")

# 5. Dominant gauge
dominant = recent_gauges[GAUGES].mean().idxmax()
print(f"\nConclusion: {dominant} dominates in recent years - it grew from "
      f"{recent_gauges[dominant].iloc[0]} to {recent_gauges[dominant].iloc[-1]}, "
      "while Metre Gauge fell sharply and Narrow Gauge stayed small.")


# ---------------------------------------------------------------------------
# Scenario 4: Feature Engineering + Pie Chart
# ---------------------------------------------------------------------------
header("Scenario 4: Feature Engineering + Pie Chart")

# 1-2. Sum of each gauge across all years, stored in a Series
gauge_totals = df[GAUGES].sum()
print("Total of each gauge across all years:\n", gauge_totals)
print("\nPercentage share:\n", (gauge_totals / gauge_totals.sum() * 100).round(2))

# 3-4. Pie chart with percentage labels
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(gauge_totals, labels=gauge_totals.index, autopct="%1.1f%%",
       startangle=90, colors=[COLORS[g] for g in GAUGES],
       wedgeprops={"edgecolor": "white"})
ax.set_title("Overall Contribution of Each Gauge (1964-65 to 2012-13)")
save(fig, "scenario4_gauge_contribution_pie.png")

# 5. Interpretation
top = gauge_totals.idxmax()
print(f"\nConclusion: {top} contributes the most "
      f"({gauge_totals[top] / gauge_totals.sum() * 100:.1f}% of all track across "
      "the period), followed by Metre Gauge; Narrow Gauge is the smallest.")


# ---------------------------------------------------------------------------
# Scenario 5: Advanced Analysis + Multiple Graphs
# ---------------------------------------------------------------------------
header("Scenario 5: Advanced Analysis + Multiple Graphs")

# 1. Percentage columns
for g in GAUGES:
    df[f"% {g}"] = (df[g] / df["Total"] * 100).round(2)
pct_cols = [f"% {g}" for g in GAUGES]
print(df[["Year"] + pct_cols].to_string(index=False))

# 2. Yearly growth of Total using np.diff
growth = np.diff(df["Total"].to_numpy())
df["Total Growth"] = np.insert(growth, 0, 0)  # first year has no previous year
print("\nYearly growth of Total (np.diff):\n",
      df[["Year", "Total", "Total Growth"]].to_string(index=False))

# 3a. Line graph for all gauges
fig, ax = plt.subplots(figsize=(12, 6))
for g in GAUGES:
    ax.plot(df["Year"], df[g], marker="o", markersize=3, label=g, color=COLORS[g])
ax.set_title("Trend of All Railway Gauges Over Time")
ax.set_xlabel("Year")
ax.set_ylabel("Track Length")
ax.set_xticks(range(0, len(df), 3))
ax.set_xticklabels(df["Year"][::3], rotation=45)
ax.legend()
ax.grid(alpha=0.3)
save(fig, "scenario5_all_gauges_line.png")

# 3b. Stacked bar chart showing composition (%)
fig, ax = plt.subplots(figsize=(14, 6))
bottom = np.zeros(len(df))
for g in GAUGES:
    ax.bar(df["Year"], df[f"% {g}"], bottom=bottom, label=g, color=COLORS[g])
    bottom += df[f"% {g}"].to_numpy()
ax.set_title("Gauge Composition Over Time (Stacked %)")
ax.set_xlabel("Year")
ax.set_ylabel("Share of Total Track (%)")
ax.set_ylim(0, 100)
ax.set_xticks(range(0, len(df), 3))
ax.set_xticklabels(df["Year"][::3], rotation=45)
ax.legend(loc="lower left")
save(fig, "scenario5_gauge_composition_stacked_bar.png")

# Extra: yearly growth chart highlighting top growth years
top_growth = df.iloc[1:].nlargest(3, "Total Growth")
fig, ax = plt.subplots(figsize=(14, 5))
bar_colors = ["#2ca02c" if v >= 0 else "#d62728" for v in df["Total Growth"]]
ax.bar(df["Year"], df["Total Growth"], color=bar_colors)
for _, r in top_growth.iterrows():
    ax.annotate(f"+{r['Total Growth']}", (r["Year"], r["Total Growth"]),
                ha="center", va="bottom", fontweight="bold")
ax.axhline(0, color="black", linewidth=0.8)
ax.set_title("Yearly Growth of Total Track (np.diff) - Top 3 Years Labelled")
ax.set_xlabel("Year")
ax.set_ylabel("Change vs Previous Year")
ax.set_xticks(range(0, len(df), 3))
ax.set_xticklabels(df["Year"][::3], rotation=45)
save(fig, "scenario5_total_yearly_growth_bar.png")

# 4. Highlights
print("\nYears with highest growth in Total:")
print(top_growth[["Year", "Total Growth"]].to_string(index=False))

print("\nChange in each gauge (first year -> last year):")
for g in GAUGES:
    start, end = df[g].iloc[0], df[g].iloc[-1]
    status = "DECLINE" if end < start else "GROWTH"
    print(f"  {g:13s}: {start} -> {end} ({end - start:+d}, "
          f"{(end - start) / start * 100:+.1f}%)  {status}")

peak_mg = df.loc[df["Metre Gauge"].idxmax(), "Year"]
peak_ng = df.loc[df["Narrow Gauge"].idxmax(), "Year"]
print(f"  Metre Gauge peaked in {peak_mg} and declined steadily after.")
print(f"  Narrow Gauge peaked in {peak_ng} and declined after.")

# 5. Final conclusion
bg_start, bg_end = df["% Broad Gauge"].iloc[0], df["% Broad Gauge"].iloc[-1]
print("\nFINAL CONCLUSION - Is the railway system shifting towards a single "
      "dominant gauge?")
print(f"  YES. Broad Gauge's share rose from {bg_start:.1f}% in {df['Year'].iloc[0]} "
      f"to {bg_end:.1f}% in {df['Year'].iloc[-1]}. Metre Gauge fell by about "
      f"{(1 - df['Metre Gauge'].iloc[-1] / df['Metre Gauge'].iloc[0]) * 100:.0f}% "
      "and Narrow Gauge also declined, while Total stayed almost flat. This shows "
      "Metre and Narrow gauge lines being converted to Broad Gauge, which is "
      "becoming the single dominant gauge.")

# Save the processed dataset too
df.to_csv(os.path.join(BASE_DIR, "railway_gauges_processed.csv"), index=False)
print("\nSaved processed data -> railway_gauges_processed.csv")
