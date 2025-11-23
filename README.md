# 🎬 Netflix Popular Movies & TV Shows Analysis

A data analysis project to discover the hottest and most popular content on Netflix using the `netflix_titles.csv` dataset.

## 📊 What This Project Does

This project analyzes Netflix content to find:

1. **Most Popular Genres** - What categories dominate Netflix?
2. **Top Countries** - Which countries produce the most content?
3. **Prolific Directors** - Who are the most active filmmakers?
4. **Featured Actors** - Which actors appear most frequently?
5. **Recent Trends** - What's being added recently?
6. **Content Ratings** - Distribution of maturity levels
7. **Release Patterns** - When was the content originally released?
8. **Movies vs TV Shows** - Platform content balance

## 🚀 Quick Start

### Prerequisites

Install required Python packages:

```bash
pip install pandas matplotlib seaborn
```

### Run the Analysis

1. **Text-based Analysis** (displays results in terminal):
```bash
python netflix_analysis.py
```

2. **Visual Analysis** (creates PNG charts):
```bash
python netflix_visualizations.py
```

## 📁 Project Structure

```
project_melville/
├── archive/
│   └── netflix_titles.csv          # Netflix dataset
├── netflix_analysis.py              # Text-based analysis script
├── netflix_visualizations.py        # Chart generation script
└── README.md                        # This file
```

## 📈 Output Files

After running `netflix_visualizations.py`, you'll get:

- `1_content_distribution.png` - Movies vs TV Shows pie chart
- `2_top_genres.png` - Top 10 most popular genres
- `3_top_countries.png` - Top 10 content-producing countries
- `4_content_over_time.png` - Content additions timeline
- `5_ratings_distribution.png` - Content ratings breakdown
- `6_release_years.png` - Release year distribution
- `7_top_actors.png` - Most featured actors
- `8_top_directors.png` - Most prolific directors

## 🔍 What Makes Content "Popular" Here?

Since the CSV doesn't include view counts or ratings, we measure "popularity" by:

- **Frequency** - Most common genres/categories
- **Volume** - Most prolific creators and actors
- **Recency** - Recently added "hot" content
- **Representation** - Geographic and temporal distribution

## 🎯 Key Insights You'll Discover

- Which genres Netflix invests in most
- International vs domestic content balance
- Content maturity trends
- Production timeline patterns
- Star power and director influence

## 💡 Ideas to Extend This Project

1. **Sentiment Analysis** - Analyze descriptions for themes
2. **Duration Trends** - Compare movie lengths over time
3. **Release Lag** - Time between release and Netflix addition
4. **Genre Combinations** - Most common genre pairings
5. **Country-Genre Patterns** - What genres each country specializes in
6. **Cast Networks** - Actors who frequently work together

## 📊 Sample Output

```
NETFLIX CONTENT ANALYSIS
================================================================================

Total entries: 8807
Movies: 6131
TV Shows: 2676

TOP 10 MOST POPULAR GENRES/CATEGORIES
================================================================================

Genre                              Count
--------------------------------------------------
International Movies                2752
Dramas                              2427
Comedies                            1674
...
```

## 🛠️ Technologies Used

- **Python 3.x**
- **Pandas** - Data manipulation and analysis
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical visualization
- **Collections** - Efficient counting

## 📝 Notes

- The dataset contains ~8,800 titles
- Data includes content up to 2021
- Missing values are handled gracefully
- Visualizations use Netflix's brand colors (#E50914 red and #221f1f black)

## 🤝 Contributing

Feel free to extend this analysis! Some ideas:
- Add interactive visualizations (Plotly)
- Create a web dashboard (Streamlit)
- Perform time series forecasting
- Build a recommendation system

---

**Happy Analyzing! 🍿**
