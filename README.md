# 🎵 HIT FACTORY — Spotify Music Market Intelligence

### Discover the Sound Behind Popular Music

HIT FACTORY is an exploratory data analysis (EDA) project that transforms Spotify track data into meaningful music-market insights.

The project investigates genre popularity, audio characteristics, and relationships between musical features and track popularity through Python-based analysis and an interactive Streamlit dashboard.

It is designed around a real-world business scenario: helping a record label explore potential music-market opportunities and make more informed artist-signing decisions.

---

## 🎯 Business Problem

A record label wants to identify promising music genres and understand which audio characteristics are commonly associated with popular tracks.

Rather than relying entirely on assumptions, the label can use data-driven insights to explore:

- Which genres have the highest average popularity?
- How do audio characteristics relate to track popularity?
- What patterns can be observed across different music genres?
- Which genres may deserve further market research?

**Objective:** Turn raw music data into actionable insights that can support music-market exploration and strategic decision-making.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Interactive dashboard |
| HTML | Landing page structure |
| CSS | Landing page styling |

---

## 📊 Project Features

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Genre popularity comparison
- Music audio-feature analysis
- Correlation heatmap
- Popularity and energy distributions
- Interactive genre filtering
- KPI dashboard
- Genre performance ranking
- Business insights and recommendations

---

## 🔍 Analysis Workflow

**1. Data Preparation**
- Load the Spotify dataset.
- Inspect missing values and duplicate records.
- Clean and prepare the dataset for analysis.

**2. Exploratory Data Analysis**
- Explore genre distributions.
- Analyze track popularity.
- Investigate audio characteristics such as energy, danceability, valence, and tempo.

**3. Visualization**
- Create charts to identify patterns and relationships.
- Compare genre performance.
- Explore correlations between numerical music features.

**4. Business Insights**
- Identify genres with high average popularity.
- Summarize important music characteristics.
- Develop recommendations for further market research.

---

## 💡 Key Findings

The analysis identified **Pop-film** as the genre with the highest average popularity in the analyzed dataset.

The project also explores relationships between popularity and audio characteristics, including:

- Energy
- Danceability
- Valence
- Acousticness
- Tempo

These findings represent patterns in the available dataset. They should not be interpreted as guarantees of commercial success.

---

## 📁 Project Structure

```text
Hit-Factory-Spotify-EDA/
│
├── data/
│   └── spotify.zip
│
├── charts/
│   └── Generated visualization files
│
├── analysis.py
├── dashboard.py
├── index.html
├── style.css
├── README.md
└── requirements.txt
```

---

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/MahrabaMarjan/Hit-Factory-Spotify-EDA.git
```

### 2. Navigate to the project folder

```bash
cd Hit-Factory-Spotify-EDA
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the analysis

```bash
python analysis.py
```

### 5. Launch the interactive dashboard

```bash
streamlit run dashboard.py
```

The dashboard will open in your browser.

To view the landing page, open `index.html` using VS Code Live Server.

---

## 📸 Dashboard Preview

_Add screenshots of the landing page and interactive dashboard here._

---

## 🎯 Project Goal

To demonstrate how Python-based data analytics, exploratory data analysis, and interactive visualization can transform raw music data into useful business insights.

---

## 👩‍💻 Tools & Skills Demonstrated

Python • Pandas • NumPy • Matplotlib • Seaborn • Streamlit • EDA • Data Cleaning • Data Visualization • Business Insights

---

**HIT FACTORY | Explore. Analyze. Discover.**

*A student data analytics project.*
