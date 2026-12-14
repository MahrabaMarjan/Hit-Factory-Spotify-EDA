import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# PAGE CONFIGURATION
st.set_page_config(
    page_title="HIT FACTORY | Spotify Analytics",
    page_icon="🎵",
    layout="wide"
)

# CUSTOM DASHBOARD DESIGN
st.markdown("""
<style>
/* SIDEBAR DESIGN */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101010, #181818);
    border-right: 1px solid #252525;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #1DB954 !important;
    font-weight: 800;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #eeeeee;
}

/* Genre dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #242424;
    border: 1px solid #1DB954;
    border-radius: 10px;
    color: white;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: #333333;
}

/* Sidebar captions */
[data-testid="stSidebar"] .stCaption {
    color: #888888 !important;
}

.stApp {
    background-color: #0b0b0b;
    color: white;
}

h1 {
    color: #1DB954 !important;
    font-size: 55px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: white !important;
}

[data-testid="stMetric"] {
    background-color: #181818;
    border: 1px solid #282828;
    padding: 22px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #1DB954;
}

[data-testid="stMetricLabel"] {
    color: #b3b3b3;
}

.stMarkdown {
    color: #b3b3b3;
}

hr {
    border-color: #282828;
}
</style>
""", unsafe_allow_html=True)

# LOAD DATA
df = pd.read_csv("data/spotify.zip")

df = df.dropna(subset=["artists", "album_name", "track_name"])
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# SIDEBAR

st.sidebar.title("🎵 HIT FACTORY")

st.sidebar.markdown("---")

st.sidebar.subheader("Market Filters")

selected_genre = st.sidebar.selectbox(
    "Choose a Genre",
    ["All Genres"] + sorted(df["track_genre"].unique())
)

if selected_genre != "All Genres":
    df = df[df["track_genre"] == selected_genre]

st.sidebar.markdown("---")

st.sidebar.caption(
    "Spotify Music Market Intelligence"
)

st.sidebar.caption(
    "Explore • Analyze • Decide"
)

# DASHBOARD TITLE
st.title("🎵 HIT FACTORY")
st.subheader("Spotify Music Market Intelligence")
st.markdown(
    "Discover promising genres, explore music trends, "
    "and identify opportunities for record-label investment."
)

st.divider()
# GENRE EXPLORER

st.subheader("🎧 Explore the Music Market", anchor="discover-genres")

genre_list = sorted(df["track_genre"].unique())

selected_genres = st.multiselect(
    "Select genres to explore",
    genre_list,
    default=genre_list[:5]
)

filtered_df = df[df["track_genre"].isin(selected_genres)]

genre_popularity = (
    filtered_df.groupby("track_genre")["popularity"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(12, 5))

ax.barh(
    genre_popularity.index,
    genre_popularity.values,
    color="#1DB954"
)

ax.set_xlabel("Average Popularity")
ax.set_ylabel("Genre")
ax.set_title("Average Popularity by Genre", color="white")

ax.set_facecolor("#181818")
fig.patch.set_facecolor("#0b0b0b")
ax.tick_params(colors="white")
ax.xaxis.label.set_color("white")
ax.yaxis.label.set_color("white")
ax.title.set_color("white")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# MUSIC CHARACTERISTICS ANALYSIS

st.divider()
st.subheader("📊 Discover the Hit Formula", anchor="find-the-hit-formula")

col1, col2 = st.columns(2)

with col1:
    feature = st.selectbox(
        "Choose a music characteristic",
        ["energy", "danceability", "valence", "acousticness", "tempo"]
    )

with col2:
    st.write("Explore how the selected characteristic relates to track popularity.")

fig, ax = plt.subplots(figsize=(9, 5))

sample_size = min(3000, len(df))

sns.scatterplot(
    data=df.sample(sample_size, random_state=42),
    x=feature,
    y="popularity",
    alpha=0.4,
    color="#1DB954",
    ax=ax
)

ax.set_facecolor("#181818")
fig.patch.set_facecolor("#0b0b0b")
ax.tick_params(colors="white")
ax.set_xlabel(feature.title(), color="white")
ax.set_ylabel("Popularity", color="white")
ax.set_title(f"{feature.title()} vs Popularity", color="white")

st.pyplot(fig)
plt.close(fig)

# MUSIC MARKET DISTRIBUTION

st.divider()
st.header("🎼 Understand the Music Market", anchor="explore-market")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Popularity Distribution")

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.histplot(
        df["popularity"],
        bins=30,
        color="#1DB954",
        ax=ax
    )

    ax.set_facecolor("#181818")
    fig.patch.set_facecolor("#0b0b0b")
    ax.tick_params(colors="white")
    ax.set_xlabel("Popularity", color="white")
    ax.set_ylabel("Number of Tracks", color="white")

    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.subheader("Energy Distribution")

    fig, ax = plt.subplots(figsize=(8, 4))

    sns.histplot(
        df["energy"],
        bins=30,
        color="#1DB954",
        ax=ax
    )

    ax.set_facecolor("#181818")
    fig.patch.set_facecolor("#0b0b0b")
    ax.tick_params(colors="white")
    ax.set_xlabel("Energy", color="white")
    ax.set_ylabel("Number of Tracks", color="white")

    st.pyplot(fig)
    plt.close(fig)

# KEY METRICS
col1, col2, col3, col4 = st.columns(4)

top_genre = (
    df.groupby("track_genre")["popularity"]
    .mean()
    .idxmax()
)

with col1:
    st.metric("Total Tracks", f"{len(df):,}")

with col2:
    st.metric("Average Popularity", f"{df['popularity'].mean():.2f}")

with col3:
    st.metric("Top Genre", top_genre.title())

with col4:
    st.metric("Average Energy", f"{df['energy'].mean():.2f}")

st.divider()

st.success("Dataset loaded successfully!")

# CORRELATION ANALYSIS

st.divider()
st.header("🔥 Music Feature Correlation")

numeric_columns = [
    "popularity",
    "danceability",
    "energy",
    "loudness",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo"
]

correlation = df[numeric_columns].corr()

fig, ax = plt.subplots(figsize=(12, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="Greens",
    fmt=".2f",
    linewidths=0.5,
    ax=ax
)

fig.patch.set_facecolor("#0b0b0b")
ax.set_facecolor("#181818")
ax.tick_params(colors="white")

plt.title(
    "Correlation Between Music Features",
    color="white",
    fontsize=15
)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# GENRE PERFORMANCE TABLE

st.divider()
st.header("🏆 Genre Performance Ranking")

genre_performance = (
    df.groupby("track_genre")
    .agg(
        Average_Popularity=("popularity", "mean"),
        Average_Energy=("energy", "mean"),
        Average_Danceability=("danceability", "mean"),
        Total_Tracks=("track_id", "count")
    )
    .sort_values(
        by="Average_Popularity",
        ascending=False
    )
    .head(15)
    .reset_index()
)

st.dataframe(
    genre_performance,
    use_container_width=True,
    hide_index=True
)
# BUSINESS INSIGHTS

st.divider()
st.header("💡 Business Insights", anchor="make-decisions")

# Highest popularity genre
top_genre = (
    df.groupby("track_genre")["popularity"]
    .mean()
    .idxmax()
)

top_popularity = (
    df.groupby("track_genre")["popularity"]
    .mean()
    .max()
)

# Average audio features
avg_energy = df["energy"].mean()
avg_danceability = df["danceability"].mean()
avg_valence = df["valence"].mean()

st.subheader("Key Findings")

st.write(
    f"🎵 **Top genre by average popularity:** "
    f"{top_genre.title()} ({top_popularity:.2f})"
)

st.write(
    f"⚡ **Average energy:** {avg_energy:.2f}"
)

st.write(
    f"💃 **Average danceability:** {avg_danceability:.2f}"
)

st.write(
    f"😊 **Average valence:** {avg_valence:.2f}"
)

st.subheader("Record Label Recommendations")

st.info(
    f"Explore genres such as {top_genre.title()}, "
    "which has the highest average popularity in this dataset. "
    "Investigate its audience and market potential before making "
    "signing decisions."
)

st.warning(
    "Popularity alone does not guarantee commercial success. "
    "Consider multiple audio features, audience demand, and market trends."
)

st.caption("HIT FACTORY | Spotify Music Market Intelligence")

# FOOTER

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <h3 style="color:#1DB954;">HIT FACTORY</h3>
        <p style="color:#b3b3b3;">
            Spotify Music Market Intelligence
        </p>
        <p style="color:#777777; font-size:12px;">
            Built with Python | Pandas | Matplotlib |
            Seaborn | Streamlit
        </p>
        <p style="color:#777777; font-size:12px;">
            Data-driven insights for smarter music decisions.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)