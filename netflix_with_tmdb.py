"""
Netflix Data Enrichment with TMDb API
Adds REAL popularity metrics to Netflix dataset!
"""

import pandas as pd
import requests
import time
from datetime import datetime
import json

# Try to import API key
try:
    from config_template import TMDB_API_KEY, TMDB_BASE_URL, REQUESTS_PER_SECOND
    if TMDB_API_KEY == 'your_api_key_here':
        print("⚠️  ERROR: Please set your TMDb API key in config_template.py")
        print("Get a free API key: https://www.themoviedb.org/settings/api")
        exit(1)
except ImportError:
    print("⚠️  ERROR: config_template.py not found!")
    exit(1)


def search_tmdb(title, year, content_type):
    """Search TMDb for a title and return popularity data"""
    try:
        # Determine search endpoint
        endpoint = 'movie' if content_type == 'Movie' else 'tv'
        
        # Search for the title
        search_url = f"{TMDB_BASE_URL}/search/{endpoint}"
        params = {
            'api_key': TMDB_API_KEY,
            'query': title,
            'year': year if content_type == 'Movie' else None
        }
        
        response = requests.get(search_url, params=params, timeout=10)
        
        if response.status_code == 200:
            results = response.json().get('results', [])
            if results:
                # Get the first (most relevant) result
                match = results[0]
                return {
                    'tmdb_id': match.get('id'),
                    'tmdb_popularity': match.get('popularity', 0),
                    'tmdb_vote_average': match.get('vote_average', 0),
                    'tmdb_vote_count': match.get('vote_count', 0),
                    'matched': True
                }
        
        return {
            'tmdb_id': None,
            'tmdb_popularity': 0,
            'tmdb_vote_average': 0,
            'tmdb_vote_count': 0,
            'matched': False
        }
    
    except Exception as e:
        print(f"Error searching for '{title}': {e}")
        return {
            'tmdb_id': None,
            'tmdb_popularity': 0,
            'tmdb_vote_average': 0,
            'tmdb_vote_count': 0,
            'matched': False
        }


def enrich_netflix_data(sample_size=None):
    """Enrich Netflix data with TMDb popularity metrics"""
    
    print("=" * 80)
    print("🎬 NETFLIX DATA ENRICHMENT WITH TMDB")
    print("=" * 80)
    
    # Load Netflix data
    print("\n📂 Loading Netflix dataset...")
    df = pd.read_csv('archive/netflix_titles.csv')
    print(f"✓ Loaded {len(df)} titles")
    
    # Sample for testing (optional)
    if sample_size:
        print(f"\n⚠️  Processing sample of {sample_size} titles for testing")
        df = df.sample(n=sample_size, random_state=42)
    
    # Initialize new columns
    df['tmdb_id'] = None
    df['tmdb_popularity'] = 0.0
    df['tmdb_vote_average'] = 0.0
    df['tmdb_vote_count'] = 0
    df['tmdb_matched'] = False
    
    print(f"\n🔍 Searching TMDb for {len(df)} titles...")
    print("This may take a while (respecting API rate limits)...\n")
    
    # Process each title
    matched = 0
    for idx, row in df.iterrows():
        # Show progress
        if idx % 10 == 0:
            print(f"Progress: {idx}/{len(df)} ({matched} matched)", end='\r')
        
        # Search TMDb
        result = search_tmdb(row['title'], row['release_year'], row['type'])
        
        # Update dataframe
        df.at[idx, 'tmdb_id'] = result['tmdb_id']
        df.at[idx, 'tmdb_popularity'] = result['tmdb_popularity']
        df.at[idx, 'tmdb_vote_average'] = result['tmdb_vote_average']
        df.at[idx, 'tmdb_vote_count'] = result['tmdb_vote_count']
        df.at[idx, 'tmdb_matched'] = result['matched']
        
        if result['matched']:
            matched += 1
        
        # Rate limiting
        time.sleep(1 / REQUESTS_PER_SECOND)
    
    print(f"\nProgress: {len(df)}/{len(df)} ({matched} matched)")
    
    # Save enriched data
    output_file = 'netflix_enriched.csv'
    df.to_csv(output_file, index=False)
    
    # Statistics
    print("\n" + "=" * 80)
    print("✅ ENRICHMENT COMPLETE!")
    print("=" * 80)
    print(f"\nMatched: {matched}/{len(df)} ({matched/len(df)*100:.1f}%)")
    print(f"Unmatched: {len(df) - matched}")
    print(f"\n💾 Saved to: {output_file}")
    
    # Show top popular titles
    print("\n" + "=" * 80)
    print("🔥 TOP 20 MOST POPULAR TITLES (by TMDb popularity)")
    print("=" * 80)
    
    popular = df[df['tmdb_matched'] == True].sort_values('tmdb_popularity', ascending=False).head(20)
    
    print(f"\n{'Title':<40} {'Type':<10} {'TMDb Pop':<12} {'Rating':<8} {'Votes':<8}")
    print("-" * 90)
    for _, row in popular.iterrows():
        title = row['title'][:38]
        print(f"{title:<40} {row['type']:<10} {row['tmdb_popularity']:<12.1f} "
              f"{row['tmdb_vote_average']:<8.1f} {row['tmdb_vote_count']:<8.0f}")
    
    return df


if __name__ == "__main__":
    # Process ALL titles - API test was successful!
    print("🚀 PROCESSING ALL TITLES - This will take 30-40 minutes")
    print("Processing 8,807 titles with rate limiting (4 requests/second)")
    print("You can monitor progress in real-time...\n")
    
    enriched_df = enrich_netflix_data()
    
    print("\n" + "=" * 80)
    print("🎉 ALL TITLES PROCESSED! Ready for final analysis!")
    print("=" * 80)
