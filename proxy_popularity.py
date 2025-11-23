"""
Proxy Popularity Analysis
Estimate popularity WITHOUT external APIs using smart indicators
"""

import pandas as pd
import numpy as np
from datetime import datetime
from collections import Counter

def load_data():
    """Load and prepare Netflix dataset"""
    df = pd.read_csv('archive/netflix_titles.csv')
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    return df


def calculate_proxy_score(df):
    """Calculate proxy popularity score using multiple indicators"""
    
    print("=" * 80)
    print("🎯 CALCULATING PROXY POPULARITY SCORES")
    print("=" * 80)
    
    # Initialize score
    df['popularity_score'] = 0.0
    
    # --- INDICATOR 1: Recency Score (0-30 points) ---
    print("\n1️⃣  Calculating Recency Score...")
    max_date = df['date_added'].max()
    df['days_since_added'] = (max_date - df['date_added']).dt.days
    
    # More recent = higher score
    df['recency_score'] = df['days_since_added'].apply(
        lambda x: 30 if pd.isna(x) else max(0, 30 - (x / 365) * 5)
    )
    df['popularity_score'] += df['recency_score']
    
    # --- INDICATOR 2: Star Power Score (0-25 points) ---
    print("2️⃣  Calculating Star Power Score...")
    
    # Count famous actors (from our analysis)
    famous_actors = ['Anupam Kher', 'Shah Rukh Khan', 'Naseeruddin Shah', 
                     'Akshay Kumar', 'Amitabh Bachchan', 'Paresh Rawal',
                     'Boman Irani', 'Om Puri', 'Samuel L. Jackson',
                     'Robert De Niro', 'Morgan Freeman', 'Tom Hanks',
                     'Leonardo DiCaprio', 'Brad Pitt', 'Meryl Streep']
    
    def count_famous_actors(cast):
        if pd.isna(cast):
            return 0
        return sum(1 for actor in famous_actors if actor in cast)
    
    df['famous_actor_count'] = df['cast'].apply(count_famous_actors)
    df['star_power_score'] = df['famous_actor_count'].apply(lambda x: min(25, x * 5))
    df['popularity_score'] += df['star_power_score']
    
    # --- INDICATOR 3: Multi-Season Score (TV Shows only, 0-20 points) ---
    print("3️⃣  Calculating Multi-Season Score...")
    
    def get_seasons(duration, content_type):
        if content_type != 'TV Show' or pd.isna(duration):
            return 0
        try:
            return int(duration.split()[0])
        except:
            return 0
    
    df['num_seasons'] = df.apply(lambda x: get_seasons(x['duration'], x['type']), axis=1)
    df['season_score'] = df['num_seasons'].apply(lambda x: min(20, x * 3))
    df['popularity_score'] += df['season_score']
    
    # --- INDICATOR 4: Popular Genre Score (0-15 points) ---
    print("4️⃣  Calculating Genre Popularity Score...")
    
    popular_genres = ['International Movies', 'Dramas', 'Comedies', 
                      'Action & Adventure', 'Thrillers', 'Horror Movies']
    
    def count_popular_genres(genres):
        if pd.isna(genres):
            return 0
        return sum(1 for genre in popular_genres if genre in genres)
    
    df['popular_genre_count'] = df['listed_in'].apply(count_popular_genres)
    df['genre_score'] = df['popular_genre_count'].apply(lambda x: min(15, x * 5))
    df['popularity_score'] += df['genre_score']
    
    # --- INDICATOR 5: Content from Popular Countries (0-10 points) ---
    print("5️⃣  Calculating Country Score...")
    
    top_countries = ['United States', 'United Kingdom', 'India', 'South Korea', 'Japan']
    
    def is_from_top_country(country):
        if pd.isna(country):
            return False
        return any(c in country for c in top_countries)
    
    df['from_top_country'] = df['country'].apply(is_from_top_country)
    df['country_score'] = df['from_top_country'].apply(lambda x: 10 if x else 0)
    df['popularity_score'] += df['country_score']
    
    # Normalize score to 0-100
    max_score = df['popularity_score'].max()
    df['popularity_score'] = (df['popularity_score'] / max_score * 100).round(1)
    
    print("\n✅ Proxy popularity scores calculated!")
    return df


def analyze_popular_content(df):
    """Analyze and display most popular content"""
    
    print("\n" + "=" * 80)
    print("🔥 TOP 30 MOST POPULAR TITLES (Proxy Score)")
    print("=" * 80)
    
    popular = df.sort_values('popularity_score', ascending=False).head(30)
    
    print(f"\n{'Title':<42} {'Type':<10} {'Year':<6} {'Score':<7} {'Reasons'}")
    print("-" * 95)
    
    for _, row in popular.iterrows():
        title = row['title'][:40]
        reasons = []
        if row['recency_score'] > 20:
            reasons.append("Recent")
        if row['famous_actor_count'] > 0:
            reasons.append(f"{row['famous_actor_count']} Stars")
        if row['num_seasons'] > 2:
            reasons.append(f"{row['num_seasons']} Seasons")
        if row['popular_genre_count'] > 1:
            reasons.append("Hot Genre")
        
        reasons_str = ", ".join(reasons) if reasons else "N/A"
        
        print(f"{title:<42} {row['type']:<10} {row['release_year']:<6.0f} "
              f"{row['popularity_score']:<7.1f} {reasons_str[:30]}")
    
    # Category analysis
    print("\n" + "=" * 80)
    print("📊 POPULAR CONTENT BY CATEGORY")
    print("=" * 80)
    
    # Top Movies
    print("\n🎬 TOP 15 POPULAR MOVIES:")
    print("-" * 60)
    top_movies = df[df['type'] == 'Movie'].sort_values('popularity_score', ascending=False).head(15)
    for i, (_, row) in enumerate(top_movies.iterrows(), 1):
        print(f"{i:2}. {row['title'][:45]:<45} ({row['popularity_score']:.1f})")
    
    # Top TV Shows
    print("\n📺 TOP 15 POPULAR TV SHOWS:")
    print("-" * 60)
    top_shows = df[df['type'] == 'TV Show'].sort_values('popularity_score', ascending=False).head(15)
    for i, (_, row) in enumerate(top_shows.iterrows(), 1):
        seasons = f"{row['num_seasons']} Seasons" if row['num_seasons'] > 0 else "N/A"
        print(f"{i:2}. {row['title'][:35]:<35} ({row['popularity_score']:.1f}) - {seasons}")
    
    # Score distribution
    print("\n" + "=" * 80)
    print("📈 POPULARITY SCORE DISTRIBUTION")
    print("=" * 80)
    
    print(f"\nHigh (75-100):   {len(df[df['popularity_score'] >= 75])} titles")
    print(f"Medium (50-75):  {len(df[(df['popularity_score'] >= 50) & (df['popularity_score'] < 75)])} titles")
    print(f"Low (25-50):     {len(df[(df['popularity_score'] >= 25) & (df['popularity_score'] < 50)])} titles")
    print(f"Very Low (0-25): {len(df[df['popularity_score'] < 25])} titles")
    
    return df


def find_hidden_gems(df):
    """Find underrated content (older but high quality indicators)"""
    
    print("\n" + "=" * 80)
    print("💎 HIDDEN GEMS (High Score Despite Age)")
    print("=" * 80)
    
    # Content added more than 2 years ago but still scores well
    old_content = df[df['days_since_added'] > 730]
    gems = old_content.sort_values('popularity_score', ascending=False).head(15)
    
    print(f"\n{'Title':<45} {'Year':<6} {'Score':<7} {'Why'}")
    print("-" * 85)
    
    for _, row in gems.iterrows():
        title = row['title'][:43]
        why = []
        if row['num_seasons'] > 2:
            why.append(f"{row['num_seasons']} seasons")
        if row['famous_actor_count'] > 0:
            why.append("Star cast")
        
        why_str = ", ".join(why) if why else "Quality genre"
        print(f"{title:<45} {row['release_year']:<6.0f} {row['popularity_score']:<7.1f} {why_str}")


def export_results(df):
    """Export results to CSV"""
    output_file = 'netflix_proxy_popularity.csv'
    
    # Select relevant columns
    export_df = df[[
        'show_id', 'type', 'title', 'director', 'cast', 'country',
        'date_added', 'release_year', 'rating', 'duration', 'listed_in',
        'popularity_score', 'recency_score', 'star_power_score',
        'season_score', 'genre_score', 'country_score',
        'famous_actor_count', 'num_seasons'
    ]].sort_values('popularity_score', ascending=False)
    
    export_df.to_csv(output_file, index=False)
    print(f"\n💾 Full results saved to: {output_file}")


if __name__ == "__main__":
    print("=" * 80)
    print("🎯 NETFLIX PROXY POPULARITY ANALYSIS")
    print("No external APIs needed!")
    print("=" * 80)
    
    # Load data
    df = load_data()
    
    # Calculate proxy scores
    df = calculate_proxy_score(df)
    
    # Analyze popular content
    df = analyze_popular_content(df)
    
    # Find hidden gems
    find_hidden_gems(df)
    
    # Export results
    export_results(df)
    
    print("\n" + "=" * 80)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 80)
    print("\n💡 Remember: These are PROXY scores, not real view counts!")
    print("For TRUE popularity, use netflix_with_tmdb.py with a free API key.")
