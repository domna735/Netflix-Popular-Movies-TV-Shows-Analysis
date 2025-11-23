"""
Netflix Popular Movies and TV Shows Analysis
Analyze the most popular content based on various metrics
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Load the dataset
df = pd.read_csv('archive/netflix_titles.csv')

print("=" * 80)
print("NETFLIX CONTENT ANALYSIS")
print("=" * 80)
print(f"\nTotal entries: {len(df)}")
print(f"Movies: {len(df[df['type'] == 'Movie'])}")
print(f"TV Shows: {len(df[df['type'] == 'TV Show'])}")

# ============================================================================
# 1. MOST POPULAR GENRES
# ============================================================================
print("\n" + "=" * 80)
print("TOP 10 MOST POPULAR GENRES/CATEGORIES")
print("=" * 80)

# Extract all genres (they're comma-separated)
all_genres = []
for genres in df['listed_in'].dropna():
    all_genres.extend([g.strip() for g in genres.split(',')])

genre_counts = Counter(all_genres)
top_genres = genre_counts.most_common(10)

print("\nGenre                              Count")
print("-" * 50)
for genre, count in top_genres:
    print(f"{genre:<35} {count:>5}")

# ============================================================================
# 2. TOP COUNTRIES PRODUCING CONTENT
# ============================================================================
print("\n" + "=" * 80)
print("TOP 10 COUNTRIES PRODUCING CONTENT")
print("=" * 80)

all_countries = []
for countries in df['country'].dropna():
    all_countries.extend([c.strip() for c in countries.split(',')])

country_counts = Counter(all_countries)
top_countries = country_counts.most_common(10)

print("\nCountry                            Count")
print("-" * 50)
for country, count in top_countries:
    print(f"{country:<35} {count:>5}")

# ============================================================================
# 3. MOST PROLIFIC DIRECTORS
# ============================================================================
print("\n" + "=" * 80)
print("TOP 10 MOST PROLIFIC DIRECTORS")
print("=" * 80)

all_directors = []
for directors in df['director'].dropna():
    all_directors.extend([d.strip() for d in directors.split(',')])

director_counts = Counter(all_directors)
top_directors = director_counts.most_common(10)

print("\nDirector                           Count")
print("-" * 50)
for director, count in top_directors:
    print(f"{director:<35} {count:>5}")

# ============================================================================
# 4. MOST FEATURED ACTORS
# ============================================================================
print("\n" + "=" * 80)
print("TOP 15 MOST FEATURED ACTORS")
print("=" * 80)

all_actors = []
for cast in df['cast'].dropna():
    all_actors.extend([actor.strip() for actor in cast.split(',')])

actor_counts = Counter(all_actors)
top_actors = actor_counts.most_common(15)

print("\nActor                              Count")
print("-" * 50)
for actor, count in top_actors:
    print(f"{actor:<35} {count:>5}")

# ============================================================================
# 5. CONTENT ADDED BY YEAR (Recent Trends)
# ============================================================================
print("\n" + "=" * 80)
print("CONTENT ADDITIONS BY YEAR (Most Recent)")
print("=" * 80)

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

year_counts = df['year_added'].value_counts().sort_index(ascending=False).head(10)
print("\nYear    Total Added")
print("-" * 30)
for year, count in year_counts.items():
    if pd.notna(year):
        print(f"{int(year)}    {count:>6}")

# ============================================================================
# 6. MOST POPULAR RATINGS
# ============================================================================
print("\n" + "=" * 80)
print("CONTENT BY RATING (Maturity Level)")
print("=" * 80)

rating_counts = df['rating'].value_counts().head(10)
print("\nRating       Count")
print("-" * 30)
for rating, count in rating_counts.items():
    print(f"{rating:<12} {count:>5}")

# ============================================================================
# 7. RECENT HOT RELEASES (Last 2 years)
# ============================================================================
print("\n" + "=" * 80)
print("RECENTLY ADDED POPULAR CONTENT (Last 50)")
print("=" * 80)

recent = df.sort_values('date_added', ascending=False).head(50)
print("\nTitle                                          Type        Year    Genres")
print("-" * 90)
for _, row in recent.iterrows():
    title = row['title'][:40] if pd.notna(row['title']) else 'N/A'
    content_type = row['type'][:10] if pd.notna(row['type']) else 'N/A'
    year = str(int(row['release_year'])) if pd.notna(row['release_year']) else 'N/A'
    genres = row['listed_in'][:30] if pd.notna(row['listed_in']) else 'N/A'
    print(f"{title:<43} {content_type:<12} {year:<7} {genres}")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE!")
print("=" * 80)
