import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the Spotify dataset
df = pd.read_csv("data/spotify.zip")

# 2. Display the first five rows
print("\n--- FIRST FIVE ROWS ---")
print(df.head())

# 3. Check dataset dimensions
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 4. Check column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 5. Check data types
print("\n--- DATASET INFORMATION ---")
df.info()

# 6. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 7. Check duplicate rows
print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

# HIT FACTORY | SPOTIFY DATA ANALYSIS
# STEP 1: DATASET INSPECTION
# ==========================================

# 1. Load Spotify dataset
df = pd.read_csv("data/spotify.zip")

# 2. Display first five rows
print("\n========== FIRST FIVE ROWS ==========")
print(df.head())

# 3. Display last five rows
print("\n========== LAST FIVE ROWS ==========")
print(df.tail())

# 4. Check dataset dimensions
print("\n========== DATASET SHAPE ==========")
print("Rows and Columns:", df.shape)

# 5. Check column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# 6. Check dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()

# 7. Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# 8. Calculate total missing values
print("\n========== TOTAL MISSING VALUES ==========")
print(df.isnull().sum().sum())

# 9. Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

print("\n========== DATASET INSPECTION COMPLETED ==========")
# STEP 2: HANDLE MISSING VALUES

df = df.dropna(subset=["artists", "album_name", "track_name"])

print("\n========== AFTER CLEANING ==========")
print("Dataset shape:", df.shape)
print("Total missing values:", df.isnull().sum().sum())
print("\n========== DATA TYPES ==========")
print(df.dtypes)
# STEP 3: REMOVE UNNECESSARY COLUMN

df = df.drop(columns=["Unnamed: 0"])

print("\n========== FINAL DATASET SHAPE ==========")
print(df.shape)

print("\n========== FINAL COLUMN NAMES ==========")
print(df.columns.tolist())
print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe())
# STEP 5: GENRE ANALYSIS

print("\n========== TOP 10 GENRES BY TRACK COUNT ==========")

genre_count = df["track_genre"].value_counts().head(10)
print(genre_count)


print("\n========== TOP 10 GENRES BY AVERAGE POPULARITY ==========")

genre_popularity = (
    df.groupby("track_genre")["popularity"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print(genre_popularity)

# STEP 6: PREMIUM GENRE POPULARITY CHART

plt.figure(figsize=(12, 7))

green_colors = [
    "#1DB954",
    "#169B45",
    "#168F45",
    "#117A3A",
    "#0E6B35",
    "#238B57",
    "#2E8B57",
    "#3CB371",
    "#66CDAA",
    "#90EE90"
]

sns.barplot(
    x=genre_popularity.values,
    y=genre_popularity.index,
    hue=genre_popularity.index,
    palette=green_colors,
    legend=False
)

plt.title(
    "TOP 10 GENRES BY AVERAGE POPULARITY",
    fontsize=16,
    fontweight="bold",
    color="white",
    pad=20
)

plt.xlabel("Average Popularity", color="white")
plt.ylabel("Music Genre", color="white")

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.xticks(color="white")
plt.yticks(color="white")

plt.grid(axis="x", linestyle="--", alpha=0.2)

plt.tight_layout()

plt.savefig(
    "charts/top_10_genres_popularity.png",
    dpi=300,
    facecolor="#121212",
    bbox_inches="tight"
)

plt.show()


# STEP 7: MUSIC FEATURES VS POPULARITY

plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=df,
    x="energy",
    y="popularity",
    alpha=0.3,
    color="#1DB954"
)

plt.title("Energy vs Track Popularity",
          fontsize=16,
          fontweight="bold",
          color="white")

plt.xlabel("Energy", color="white")
plt.ylabel("Popularity", color="white")

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.xticks(color="white")
plt.yticks(color="white")

plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/energy_vs_popularity.png",
    dpi=300,
    facecolor="#121212"
)

plt.show()


# STEP 8: DANCEABILITY VS POPULARITY

plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=df,
    x="danceability",
    y="popularity",
    alpha=0.3,
    color="#1DB954"
)

plt.title(
    "Danceability vs Track Popularity",
    fontsize=16,
    fontweight="bold",
    color="white"
)

plt.xlabel("Danceability", color="white")
plt.ylabel("Popularity", color="white")

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.xticks(color="white")
plt.yticks(color="white")

plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/danceability_vs_popularity.png",
    dpi=300,
    facecolor="#121212"
)

plt.show()


# STEP 9: VALENCE VS POPULARITY

plt.figure(figsize=(12, 7))

sns.scatterplot(
    data=df,
    x="valence",
    y="popularity",
    alpha=0.3,
    color="#1DB954"
)

plt.title(
    "Valence vs Track Popularity",
    fontsize=16,
    fontweight="bold",
    color="white"
)

plt.xlabel("Valence", color="white")
plt.ylabel("Popularity", color="white")

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.xticks(color="white")
plt.yticks(color="white")

plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/valence_vs_popularity.png",
    dpi=300,
    facecolor="#121212"
)

plt.show()


# STEP 10: CORRELATION HEATMAP
numeric_df = df.select_dtypes(include="number")

correlation = numeric_df.corr()

plt.close('all')

plt.figure(figsize=(14, 10))

sns.heatmap(
    correlation,
    annot=True,
    cmap="Greens",
    fmt=".2f",
    linewidths=0.5
)

plt.title(
    "Spotify Music Features - Correlation Heatmap",
    fontsize=16,
    fontweight="bold",
    color="white"
)

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.tight_layout()

plt.savefig(
    "charts/correlation_heatmap.png",
    dpi=300,
    facecolor="#121212"
)

plt.show()


# STEP 11: POPULARITY DISTRIBUTION

plt.figure(figsize=(12, 7))

sns.histplot(
    data=df,
    x="popularity",
    bins=30,
    kde=True,
    color="#1DB954"
)

plt.title(
    "Distribution of Spotify Track Popularity",
    fontsize=16,
    fontweight="bold",
    color="white"
)

plt.xlabel("Popularity Score", color="white")
plt.ylabel("Number of Tracks", color="white")

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.xticks(color="white")
plt.yticks(color="white")

plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/popularity_distribution.png",
    dpi=300,
    facecolor="#121212"
)

plt.show()

# STEP 12: ENERGY DISTRIBUTION

plt.figure(figsize=(12, 7))

sns.histplot(
    data=df,
    x="energy",
    bins=30,
    kde=True,
    color="#1DB954"
)

plt.title(
    "Distribution of Spotify Track Energy",
    fontsize=16,
    fontweight="bold",
    color="white"
)

plt.xlabel("Energy Score", color="white")
plt.ylabel("Number of Tracks", color="white")

plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")

plt.xticks(color="white")
plt.yticks(color="white")

plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "charts/energy_distribution.png",
    dpi=300,
    facecolor="#121212"
)

plt.show()



plt.figure(figsize=(12, 7))
sns.histplot(
    data=df,
    x="danceability",
    bins=30,
    kde=True,
    color="#1DB954"
)

plt.title("Distribution of Spotify Track Danceability", color="white", fontsize=16)
plt.xlabel("Danceability Score", color="white")
plt.ylabel("Number of Tracks", color="white")
plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")
plt.xticks(color="white")
plt.yticks(color="white")
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()
plt.savefig("charts/danceability_distribution.png", dpi=300, facecolor="#121212")
plt.show()
plt.figure(figsize=(12, 7))
sns.histplot(
    data=df,
    x="tempo",
    bins=40,
    kde=True,
    color="#1DB954"
)

plt.title("Distribution of Spotify Track Tempo", color="white", fontsize=16)
plt.xlabel("Tempo (BPM)", color="white")
plt.ylabel("Number of Tracks", color="white")
plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")
plt.xticks(color="white")
plt.yticks(color="white")
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()
plt.savefig("charts/tempo_distribution.png", dpi=300, facecolor="#121212")
plt.show()

genre_count = df["track_genre"].value_counts().head(10)

plt.figure(figsize=(12, 7))
sns.barplot(
    x=genre_count.values,
    y=genre_count.index,
    hue=genre_count.index,
    palette="Greens_r",
    legend=False
)

plt.title("Top 10 Genres by Track Count", color="white", fontsize=16)
plt.xlabel("Number of Tracks", color="white")
plt.ylabel("Genre", color="white")
plt.gca().set_facecolor("#121212")
plt.gcf().set_facecolor("#121212")
plt.xticks(color="white")
plt.yticks(color="white")
plt.grid(axis="x", alpha=0.2)
plt.tight_layout()
plt.savefig("charts/top_10_genres_by_count.png", dpi=300, facecolor="#121212")
plt.show()

# =====================================
# BUSINESS INSIGHTS
# =====================================

print("\n========== HIT FACTORY BUSINESS INSIGHTS ==========")

print("\nTotal Tracks:", len(df))

print("\nAverage Popularity:",
      round(df["popularity"].mean(), 2))

print("\nAverage Energy:",
      round(df["energy"].mean(), 2))

print("\nAverage Danceability:",
      round(df["danceability"].mean(), 2))

print("\nTOP 5 GENRES BY POPULARITY:")

top_genres = (
    df.groupby("track_genre")["popularity"]
    .mean()
    .sort_values(ascending=False)
    .head(5)
)

print(top_genres)

print("\nTOP 5 GENRES BY TRACK COUNT:")

print(df["track_genre"].value_counts().head(5))

print("\nCORRELATION WITH POPULARITY:")

print(
    df.select_dtypes(include="number")
    .corr()["popularity"]
    .sort_values(ascending=False)
)

print("\n========== ANALYSIS COMPLETED ==========")
print("TEST: REACHED THE END OF FILE")

print("========== ANALYSIS COMPLETED ==========")
