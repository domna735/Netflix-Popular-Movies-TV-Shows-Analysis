"""
Netflix Data Visualizations
Create charts and graphs to visualize popular content
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Load the dataset
df = pd.read_csv('archive/netflix_titles.csv')
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['year_added'] = df['date_added'].dt.year

print("Creating visualizations...")

# ============================================================================
# 1. Movies vs TV Shows Distribution
# ============================================================================
plt.figure(figsize=(10, 6))
type_counts = df['type'].value_counts()
colors = ['#E50914', '#221f1f']
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
plt.title('Netflix Content: Movies vs TV Shows', fontsize=16, fontweight='bold')
plt.savefig('1_content_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 1_content_distribution.png")

# ============================================================================
# 2. Top 10 Genres
# ============================================================================
plt.figure(figsize=(12, 6))
all_genres = []
for genres in df['listed_in'].dropna():
    all_genres.extend([g.strip() for g in genres.split(',')])

genre_counts = Counter(all_genres).most_common(10)
genres, counts = zip(*genre_counts)

plt.barh(genres, counts, color='#E50914')
plt.xlabel('Number of Titles', fontsize=12)
plt.title('Top 10 Most Popular Genres on Netflix', fontsize=16, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('2_top_genres.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 2_top_genres.png")

# ============================================================================
# 3. Top 10 Countries
# ============================================================================
plt.figure(figsize=(12, 6))
all_countries = []
for countries in df['country'].dropna():
    all_countries.extend([c.strip() for c in countries.split(',')])

country_counts = Counter(all_countries).most_common(10)
countries, counts = zip(*country_counts)

plt.barh(countries, counts, color='#221f1f')
plt.xlabel('Number of Titles', fontsize=12)
plt.title('Top 10 Countries Producing Netflix Content', fontsize=16, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('3_top_countries.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 3_top_countries.png")

# ============================================================================
# 4. Content Added Over Time
# ============================================================================
plt.figure(figsize=(14, 6))
year_type = df.groupby(['year_added', 'type']).size().unstack(fill_value=0)
year_type = year_type[year_type.index >= 2015]  # Last few years

year_type.plot(kind='bar', stacked=True, color=['#E50914', '#221f1f'], width=0.8)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Number of Titles Added', fontsize=12)
plt.title('Netflix Content Additions Over Time (2015+)', fontsize=16, fontweight='bold')
plt.legend(title='Content Type')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('4_content_over_time.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 4_content_over_time.png")

# ============================================================================
# 5. Content Ratings Distribution
# ============================================================================
plt.figure(figsize=(12, 6))
rating_counts = df['rating'].value_counts().head(10)

plt.bar(rating_counts.index, rating_counts.values, color='#E50914')
plt.xlabel('Rating', fontsize=12)
plt.ylabel('Number of Titles', fontsize=12)
plt.title('Top 10 Content Ratings on Netflix', fontsize=16, fontweight='bold')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('5_ratings_distribution.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 5_ratings_distribution.png")

# ============================================================================
# 6. Release Year Distribution
# ============================================================================
plt.figure(figsize=(14, 6))
recent_releases = df[df['release_year'] >= 2000]['release_year']
plt.hist(recent_releases, bins=25, color='#221f1f', edgecolor='white')
plt.xlabel('Release Year', fontsize=12)
plt.ylabel('Number of Titles', fontsize=12)
plt.title('Netflix Content by Release Year (2000-Present)', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('6_release_years.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 6_release_years.png")

# ============================================================================
# 7. Top 15 Actors
# ============================================================================
plt.figure(figsize=(12, 8))
all_actors = []
for cast in df['cast'].dropna():
    all_actors.extend([actor.strip() for actor in cast.split(',')])

actor_counts = Counter(all_actors).most_common(15)
actors, counts = zip(*actor_counts)

plt.barh(actors, counts, color='#E50914')
plt.xlabel('Number of Titles', fontsize=12)
plt.title('Top 15 Most Featured Actors on Netflix', fontsize=16, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('7_top_actors.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 7_top_actors.png")

# ============================================================================
# 8. Top 10 Directors
# ============================================================================
plt.figure(figsize=(12, 6))
all_directors = []
for directors in df['director'].dropna():
    all_directors.extend([d.strip() for d in directors.split(',')])

director_counts = Counter(all_directors).most_common(10)
directors, counts = zip(*director_counts)

plt.barh(directors, counts, color='#221f1f')
plt.xlabel('Number of Titles', fontsize=12)
plt.title('Top 10 Most Prolific Directors on Netflix', fontsize=16, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('8_top_directors.png', dpi=300, bbox_inches='tight')
print("✓ Saved: 8_top_directors.png")

print("\n" + "="*60)
print("All visualizations saved successfully!")
print("="*60)
plt.close('all')
