"""
Netflix Popular Content Finder
Interactive tool to find specific popular movies and TV shows
"""

import pandas as pd
from datetime import datetime

def load_data():
    """Load and prepare the Netflix dataset"""
    df = pd.read_csv('archive/netflix_titles.csv')
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    return df

def find_by_genre(df, genre, limit=20):
    """Find popular content by genre"""
    matches = df[df['listed_in'].str.contains(genre, case=False, na=False)]
    recent = matches.sort_values('date_added', ascending=False).head(limit)
    
    print(f"\n🎬 TOP {limit} RECENT '{genre.upper()}' CONTENT")
    print("=" * 100)
    for idx, row in recent.iterrows():
        print(f"\n📌 {row['title']} ({row['release_year']})")
        print(f"   Type: {row['type']} | Rating: {row['rating']} | Added: {row['date_added'].strftime('%B %d, %Y') if pd.notna(row['date_added']) else 'N/A'}")
        if pd.notna(row['cast']):
            print(f"   Cast: {row['cast'][:100]}...")
        if pd.notna(row['description']):
            print(f"   📝 {row['description'][:150]}...")

def find_by_country(df, country, limit=15):
    """Find popular content by country"""
    matches = df[df['country'].str.contains(country, case=False, na=False)]
    recent = matches.sort_values('date_added', ascending=False).head(limit)
    
    print(f"\n🌍 TOP {limit} RECENT CONTENT FROM '{country.upper()}'")
    print("=" * 100)
    for idx, row in recent.iterrows():
        print(f"\n📌 {row['title']} ({row['release_year']})")
        print(f"   Type: {row['type']} | Rating: {row['rating']}")
        print(f"   Genres: {row['listed_in']}")

def find_by_actor(df, actor_name, limit=15):
    """Find content featuring specific actor"""
    matches = df[df['cast'].str.contains(actor_name, case=False, na=False)]
    
    print(f"\n⭐ CONTENT FEATURING '{actor_name.upper()}'")
    print("=" * 100)
    print(f"Found {len(matches)} titles\n")
    
    for idx, row in matches.head(limit).iterrows():
        print(f"📌 {row['title']} ({row['release_year']}) - {row['type']}")
        print(f"   {row['listed_in']}")

def find_trending_recent(df, days=365, limit=30):
    """Find most recently added content (trending)"""
    cutoff_date = datetime.now() - pd.Timedelta(days=days)
    recent = df[df['date_added'] >= cutoff_date]
    recent = recent.sort_values('date_added', ascending=False).head(limit)
    
    print(f"\n🔥 TRENDING: CONTENT ADDED IN LAST {days} DAYS")
    print("=" * 100)
    for idx, row in recent.iterrows():
        print(f"\n📌 {row['title']} ({row['release_year']})")
        print(f"   Type: {row['type']} | Rating: {row['rating']} | Added: {row['date_added'].strftime('%B %d, %Y')}")
        print(f"   Genres: {row['listed_in']}")
        if pd.notna(row['description']):
            print(f"   📝 {row['description'][:120]}...")

def find_binge_worthy_shows(df, min_seasons=3):
    """Find TV shows with multiple seasons (binge-worthy)"""
    tv_shows = df[df['type'] == 'TV Show'].copy()
    
    # Extract number of seasons
    def get_seasons(duration):
        if pd.isna(duration):
            return 0
        try:
            return int(duration.split()[0])
        except:
            return 0
    
    tv_shows['num_seasons'] = tv_shows['duration'].apply(get_seasons)
    binge_worthy = tv_shows[tv_shows['num_seasons'] >= min_seasons]
    binge_worthy = binge_worthy.sort_values('num_seasons', ascending=False)
    
    print(f"\n📺 BINGE-WORTHY TV SHOWS ({min_seasons}+ SEASONS)")
    print("=" * 100)
    for idx, row in binge_worthy.head(20).iterrows():
        print(f"\n📌 {row['title']} - {row['num_seasons']} Seasons")
        print(f"   Rating: {row['rating']} | Genres: {row['listed_in']}")
        if pd.notna(row['description']):
            print(f"   📝 {row['description'][:120]}...")

def find_by_director(df, director_name, limit=10):
    """Find content by specific director"""
    matches = df[df['director'].str.contains(director_name, case=False, na=False)]
    
    print(f"\n🎬 CONTENT DIRECTED BY '{director_name.upper()}'")
    print("=" * 100)
    print(f"Found {len(matches)} titles\n")
    
    for idx, row in matches.head(limit).iterrows():
        print(f"📌 {row['title']} ({row['release_year']}) - {row['type']}")
        print(f"   Rating: {row['rating']} | {row['listed_in']}")

# Main execution
if __name__ == "__main__":
    print("=" * 100)
    print("🎬 NETFLIX POPULAR CONTENT FINDER 🎬")
    print("=" * 100)
    
    df = load_data()
    
    # Example searches - uncomment what you want to explore:
    
    # 1. Find action movies
    find_by_genre(df, "Action", limit=15)
    
    # 2. Find horror content
    # find_by_genre(df, "Horror", limit=15)
    
    # 3. Find content from India
    # find_by_country(df, "India", limit=15)
    
    # 4. Find content featuring a specific actor
    # find_by_actor(df, "Shah Rukh Khan", limit=10)
    
    # 5. Find recently added (trending)
    # find_trending_recent(df, days=180, limit=20)
    
    # 6. Find binge-worthy shows
    # find_binge_worthy_shows(df, min_seasons=4)
    
    # 7. Find Martin Scorsese films
    # find_by_director(df, "Martin Scorsese", limit=15)
    
    print("\n" + "=" * 100)
    print("💡 TIP: Edit this file to uncomment different searches!")
    print("=" * 100)
