# PROJECT NAME : IGN GAME REVIEWS - A Data Journey Through Game Scores
# DATASET      : ign.csv  (title, platform, score, genre, editors_choice,
#                          release_year, release_month, release_day ...)
# TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
# STORY: IGN reviewers give every game a score from 0 to 10.
#        In this project we load the data, clean it, draw graphs and
#        finally answer three big questions:
#        "Which years scored highest? Did high scores increase over time?
#         Does an Editors' Choice badge mean a high score?"
#
# HOW TO RUN : keep this main.py and ign.csv in the same folder, then
#              python main.py
# NOTE       : All graphs are saved automatically inside a folder called
#              "graphs"
# =====================================================================


# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================
import os                          # to create the "graphs" folder
import pandas as pd                # to load the CSV and work with tables (DataFrame)
import numpy as np                 # for maths: np.diff, np.where, np.corrcoef
import matplotlib.pyplot as plt    # to draw and save the graphs


# =====================================================================
# SETTINGS  (change them here only, nowhere else)
# =====================================================================
CSV_FILE = "ign.csv"                   # name of the dataset file
GRAPH_FOLDER = "graphs"                # folder where all graphs will be saved

# Create the graphs folder. exist_ok=True means "no error if it already exists"
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# =====================================================================
# SCENARIO 1 : Data Loading & Preprocessing
# =====================================================================
"""You are given the ign.csv dataset containing game reviews.
Tasks:
1. Load the dataset using Pandas.
2. Display: first 5 rows (head()), last 5 rows (tail()), shape of dataset.
3. Remove the unnecessary column: "Unnamed: 0" (index column).
4. Check for missing values in: score, genre, platform.
5. Handle missing values: fill score with mean, genre with mode.
6. Ensure correct data types: score -> float,
   release_year, release_month, release_day -> integer."""

print("\n" + "=" * 60)
print("SCENARIO 1 : Data Loading & Preprocessing")
print("=" * 60)

# 1. Load the dataset using Pandas
df = pd.read_csv(CSV_FILE)

# 2. Display the first 5 rows, last 5 rows and the shape
print("\nFirst 5 rows:")
print(df.head())                       # head() shows the first 5 rows by default

print("\nLast 5 rows:")
print(df.tail())                       # tail() shows the last 5 rows by default

print("\nShape of the dataset (rows, columns):", df.shape)

# 3. Remove the unnecessary column "Unnamed: 0" (it is only a copy of the index)
df = df.drop(columns=["Unnamed: 0"])

# 4. Check for missing values in score, genre and platform
print("\nMissing values (before):")
print(df[["score", "genre", "platform"]].isnull().sum())   # isnull().sum() counts empty cells

# 5. Handle missing values
# score is a number  -> fill with the MEAN (average)
# genre is text      -> fill with the MODE (most frequent value)
# mode() can return several values, so [0] takes the first one
df["score"] = df["score"].fillna(df["score"].mean())
df["genre"] = df["genre"].fillna(df["genre"].mode()[0])

print("\nMissing values (after):")
print(df[["score", "genre", "platform"]].isnull().sum())

# 6. Ensure correct data types
df["score"] = df["score"].astype(float)
for col in ["release_year", "release_month", "release_day"]:
    df[col] = df[col].astype(int)

print("\nData types after conversion:")
print(df.dtypes)


# =====================================================================
# SCENARIO 2 : Line Graph (Score Trend) + Save
# =====================================================================
"""You want to analyze how game scores change over time.
Tasks:
1. Group data by release_year.
2. Calculate average score per year using Pandas.
3. Convert results into NumPy arrays.
4. Plot a line graph: X-axis -> release_year, Y-axis -> average score.
5. Add: Title "Average Game Score Over Years" and axis labels.
6. Save the graph: plt.savefig("avg_score_trend.png")"""

print("\n" + "=" * 60)
print("SCENARIO 2 : Average Score Trend (Line Graph)")
print("=" * 60)

# 1 & 2. Group by release_year and take the average score of every year
yearly_avg = df.groupby("release_year")["score"].mean()
print(yearly_avg.round(3))

# 3. Convert the results into NumPy arrays
years = yearly_avg.index.to_numpy()        # array of years
avg_scores = yearly_avg.to_numpy()         # array of average scores

# 4 & 5. Plot the line graph with title and axis labels
plt.figure(figsize=(10, 5))
plt.plot(years, avg_scores, marker="o", color="darkblue")
plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True)
plt.tight_layout()

# 6. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "avg_score_trend.png"))
plt.show()
plt.close()

# NOTE: the year 1970 has only ONE game (score 8.5), so it is an outlier.
# That is why the line falls steeply from 1970 to 1996.
print("\nGames in 1970:", (df["release_year"] == 1970).sum(),
      "-> too few to be a real trend (outlier).")


# =====================================================================
# SCENARIO 3 : Filtering + Bar Chart + Save
# =====================================================================
"""You want to compare top platforms.
Tasks:
1. Filter dataset where score > 7.
2. Count number of high-rated games per platform.
3. Select top 10 platforms using Pandas.
4. Convert data into NumPy arrays.
5. Plot a bar chart: X-axis -> platform, Y-axis -> count of games.
6. Rotate x-axis labels for readability.
7. Save the graph: plt.savefig("top_platforms_bar.png")"""

print("\n" + "=" * 60)
print("SCENARIO 3 : Top 10 Platforms with High-Rated Games (Bar Chart)")
print("=" * 60)

# 1. Filter: keep only games with score greater than 7
high_rated = df[df["score"] > 7]

# 2 & 3. Count games per platform, then keep the 10 biggest counts
# value_counts() already sorts from biggest to smallest, head(10) keeps the top 10
top_platforms = high_rated["platform"].value_counts().head(10)
print(top_platforms)

# 4. Convert into NumPy arrays
platform_names = top_platforms.index.to_numpy()
platform_counts = top_platforms.to_numpy()
print("\nNumPy arrays:")
print(platform_names)
print(platform_counts)

# 5 & 6. Bar chart with rotated x-axis labels
plt.figure(figsize=(10, 6))
plt.bar(platform_names, platform_counts, color="tab:blue")
plt.title("Top 10 Platforms by High-Rated Games (score > 7)")
plt.xlabel("Platform")
plt.ylabel("Number of Games")
plt.xticks(rotation=45, ha="right")       # rotate so the names do not overlap
plt.tight_layout()

# 7. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "top_platforms_bar.png"))
plt.show()
plt.close()

print("\nPlatform with the most high-rated games:", platform_names[0],
      f"({platform_counts[0]} games)")


# =====================================================================
# SCENARIO 4 : Aggregation + Pie Chart + Save
# =====================================================================
"""You want to analyze genre distribution.
Tasks:
1. Count the number of games per genre.
2. Select top 5 genres using Pandas.
3. Prepare labels and values.
4. Plot a pie chart: Labels -> genre, Values -> count.
5. Add percentage labels (autopct).
6. Save the graph: plt.savefig("genre_distribution.png")"""

print("\n" + "=" * 60)
print("SCENARIO 4 : Genre Distribution (Pie Chart)")
print("=" * 60)

# 1 & 2. Count games per genre and keep the top 5
top_genres = df["genre"].value_counts().head(5)
print(top_genres)

# 3. Prepare labels (genre names) and values (counts)
genre_labels = top_genres.index.to_numpy()
genre_values = top_genres.to_numpy()

# 4 & 5. Pie chart with percentage labels
# autopct="%.1f%%" writes the percentage with one decimal on every slice
plt.figure(figsize=(7, 7))
plt.pie(genre_values, labels=genre_labels, autopct="%.1f%%", startangle=90)
plt.title("Genre Distribution (Top 5)")

# 6. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "genre_distribution.png"))
plt.show()
plt.close()

# Interpretation (percentages are out of the top 5 genres only)
top_genre = genre_labels[0]
top_percent = genre_values[0] / genre_values.sum() * 100
print(f"\nInterpretation: {top_genre} is the biggest genre "
      f"({top_percent:.1f}% of the top 5 genres).")


# =====================================================================
# SCENARIO 5 : Advanced Analysis + Multiple Graphs
# =====================================================================
"""You are asked to perform a detailed analysis of review patterns.
Part 1: Feature Engineering
1. New column score_category: score >= 9 -> "Excellent",
   7 <= score < 9 -> "Good", score < 7 -> "Average"
2. Convert editors_choice: Y -> 1, N -> 0
Part 2: NumPy Analysis
3. Calculate yearly score growth using np.diff() on average yearly scores
Part 3: Visualizations
4. Line graph of average score per release_year
5. Stacked bar chart of score_category count per release_year
6. Histogram of score
Part 4: Save all graphs
Part 5: Insights - highest scoring years, did high scores increase over time,
        does editors_choice correlate with high scores?"""

print("\n" + "=" * 60)
print("SCENARIO 5 : Advanced Analysis + Multiple Graphs")
print("=" * 60)

# ---- Part 1: Feature engineering ----
# np.where works like an IF-ELSE for a whole column at once.
# The inner np.where handles "Good" / "Average", the outer one picks "Excellent".
df["score_category"] = np.where(df["score"] >= 9, "Excellent",
                                np.where(df["score"] >= 7, "Good", "Average"))

# map() replaces every Y with 1 and every N with 0
df["editors_choice"] = df["editors_choice"].map({"Y": 1, "N": 0})

print("\nScore category counts:")
print(df["score_category"].value_counts())
print("\nEditors' choice counts (1 = Yes, 0 = No):")
print(df["editors_choice"].value_counts())

# ---- Part 2: Yearly score growth using np.diff ----
# np.diff gives (next value - current value), so for 22 years we get 21 values.
# That is why the growth is matched with the years from the 2nd year onwards.
growth = np.diff(avg_scores)
growth_years = years[1:]

print("\nYearly score growth (change in average score):")
for y, g in zip(growth_years, growth):
    print(f"  {y}  ->  {g:+.3f}")

# ---- Part 3a: Line graph of average score per release_year ----
plt.figure(figsize=(10, 5))
plt.plot(years, avg_scores, marker="o", color="darkblue")
plt.title("Average Score Trend Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")
plt.grid(True)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "score_trend.png"))
plt.show()
plt.close()

# ---- Part 3b: Stacked bar chart of score_category per release_year ----
# groupby(...).size() counts rows, unstack() turns the categories into columns
category_counts = (df.groupby(["release_year", "score_category"])
                     .size()
                     .unstack(fill_value=0)[["Average", "Good", "Excellent"]])

plt.figure(figsize=(12, 6))
bottom_values = np.zeros(len(category_counts))          # where the next layer should start
for cat, color in zip(["Average", "Good", "Excellent"],
                      ["tab:blue", "tab:green", "tab:orange"]):
    plt.bar(category_counts.index.astype(str), category_counts[cat],
            bottom=bottom_values, label=cat, color=color)
    bottom_values = bottom_values + category_counts[cat].values   # next layer sits on top

plt.title("Score Category Distribution per Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Games")
plt.xticks(rotation=45)
plt.legend(title="score_category")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "score_category_stacked.png"))
plt.show()
plt.close()

# ---- Part 3c: Histogram of score ----
plt.figure(figsize=(8, 5))
plt.hist(df["score"], bins=20, color="tab:blue", edgecolor="white")
plt.title("Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "score_distribution.png"))
plt.show()
plt.close()

# ---- Part 5: Insights ----
print("\n" + "-" * 60)
print("INSIGHTS")
print("-" * 60)

# 5a. Which years had the highest scores?
# 1970 has only one game, so we also show the list without it.
print("\n1) Years with the highest average score:")
print(yearly_avg.sort_values(ascending=False).head(5).round(3))
print("\n   Same list WITHOUT 1970 (only one game, so not reliable):")
print(yearly_avg.drop(1970).sort_values(ascending=False).head(5).round(3))

# 5b. Did high scores increase over time?
# "High score" = Good or Excellent (score >= 7). We look at its share in every year.
high_share = (df["score"] >= 7).groupby(df["release_year"]).mean() * 100
excellent_share = (df["score"] >= 9).groupby(df["release_year"]).mean() * 100

# 1970 is left out (one game) so that the correlation is not misleading
yrs = high_share.index.to_numpy()[1:]
corr_high = np.corrcoef(yrs, high_share.to_numpy()[1:])[0, 1]
corr_avg = np.corrcoef(yrs, avg_scores[1:])[0, 1]

print("\n2) Did high scores increase over time?")
print(f"   Correlation between year and average score (1996+)       : {corr_avg:.2f}")
print(f"   Correlation between year and % of Good/Excellent (1996+)  : {corr_high:.2f}")
print(f"   Share of Good/Excellent games : {high_share.loc[1996]:.1f}% (1996) -> "
      f"{high_share.loc[2016]:.1f}% (2016)")
print(f"   Share of Excellent games      : {excellent_share.loc[1996]:.1f}% (1996) -> "
      f"{excellent_share.loc[2016]:.1f}% (2016)")
print(f"   Lowest share of Good/Excellent: {high_share.drop(1970).idxmin()} "
      f"({high_share.drop(1970).min():.1f}%)")

# 5c. Does editors_choice correlate with high scores?
corr_editors = df["editors_choice"].corr(df["score"])   # corr() gives a value from -1 to +1
avg_by_editors = df.groupby("editors_choice")["score"].mean()
excellent_with_badge = (df.loc[df["score_category"] == "Excellent", "editors_choice"].mean()) * 100

print("\n3) Does editors_choice correlate with high scores?")
print(f"   Correlation between editors_choice and score: {corr_editors:.2f}")
print(f"   Average score WITH Editors' Choice    : {avg_by_editors[1]:.2f}")
print(f"   Average score WITHOUT Editors' Choice : {avg_by_editors[0]:.2f}")
print(f"   Lowest score of any Editors' Choice game: {df.loc[df['editors_choice'] == 1, 'score'].min()}")
print(f"   Excellent games that have the badge   : {excellent_with_badge:.1f}%")

# ---- Final conclusion ----
print("\nFINAL CONCLUSION:")
if corr_avg > 0.5:
    print("- Scores improved over time: after the dip around 2006-2008 the average score")
    print("  and the share of Good/Excellent games rose to their best levels in 2012-2016.")
else:
    print("- Scores did not clearly improve over time.")
if corr_editors > 0.5:
    print("- Editors' Choice is strongly linked with high scores: those games score far")
    print("  higher on average and none of them scored below 8.")
else:
    print("- Editors' Choice is only weakly linked with high scores.")

# =====================================================================
#   END OF PROJECT - IGN GAME REVIEWS
#   All 5 scenarios done. Check the "graphs" folder for the saved images.
# =====================================================================
