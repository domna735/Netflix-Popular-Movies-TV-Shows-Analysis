"""
Comprehensive Final Popularity Analysis
Complete project WITHOUT external APIs - Using advanced proxy methods
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import Counter
from datetime import datetime

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)

def load_data():
    """Load both original and proxy popularity data"""
    df = pd.read_csv('archive/netflix_titles.csv')
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    
    # Load proxy scores
    proxy_df = pd.read_csv('netflix_proxy_popularity.csv')
    
    # Merge
    df = df.merge(proxy_df[['show_id', 'popularity_score', 'recency_score', 
                             'star_power_score', 'season_score', 'genre_score',
                             'famous_actor_count', 'num_seasons']], 
                  on='show_id', how='left')
    
    return df


def advanced_popularity_analysis(df):
    """Perform comprehensive popularity analysis"""
    
    print("=" * 90)
    print("🎬 COMPREHENSIVE NETFLIX POPULARITY ANALYSIS - FINAL REPORT")
    print("=" * 90)
    
    # === SECTION 1: OVERALL MOST POPULAR ===
    print("\n" + "=" * 90)
    print("🏆 TOP 50 MOST POPULAR TITLES - COMPREHENSIVE RANKING")
    print("=" * 90)
    
    top_50 = df.sort_values('popularity_score', ascending=False).head(50)
    
    print(f"\n{'Rank':<5} {'Title':<40} {'Type':<10} {'Score':<7} {'Why Popular'}")
    print("-" * 95)
    
    for rank, (_, row) in enumerate(top_50.iterrows(), 1):
        title = row['title'][:38]
        reasons = []
        if row['recency_score'] > 25:
            reasons.append("🔥Recent")
        if row['famous_actor_count'] > 0:
            reasons.append(f"⭐{int(row['famous_actor_count'])}Stars")
        if row['num_seasons'] > 3:
            reasons.append(f"📺{int(row['num_seasons'])}S")
        if row['genre_score'] > 10:
            reasons.append("🎭Hot")
        
        reason_str = " ".join(reasons) if reasons else "Quality"
        
        print(f"{rank:<5} {title:<40} {row['type']:<10} {row['popularity_score']:<7.1f} {reason_str}")
    
    # === SECTION 2: CATEGORY WINNERS ===
    print("\n" + "=" * 90)
    print("🎯 CATEGORY WINNERS - BEST IN CLASS")
    print("=" * 90)
    
    # Most Binge-Worthy (Multi-season shows)
    print("\n📺 MOST BINGE-WORTHY TV SHOWS (Seasons + Popularity):")
    print("-" * 70)
    binge = df[(df['type'] == 'TV Show') & (df['num_seasons'] >= 5)].sort_values('popularity_score', ascending=False).head(20)
    for i, (_, row) in enumerate(binge.iterrows(), 1):
        print(f"{i:2}. {row['title'][:45]:<45} {int(row['num_seasons']):2} seasons - {row['popularity_score']:.1f}")
    
    # Blockbuster Movies (High score movies)
    print("\n🎬 BLOCKBUSTER MOVIES (Highest Rated):")
    print("-" * 70)
    blockbusters = df[df['type'] == 'Movie'].sort_values('popularity_score', ascending=False).head(20)
    for i, (_, row) in enumerate(blockbusters.iterrows(), 1):
        year = int(row['release_year']) if pd.notna(row['release_year']) else 'N/A'
        print(f"{i:2}. {row['title'][:50]:<50} ({year}) - {row['popularity_score']:.1f}")
    
    # Star-Studded (Most famous actors)
    print("\n⭐ STAR-STUDDED CONTENT (Famous Casts):")
    print("-" * 70)
    stars = df[df['famous_actor_count'] > 0].sort_values(['famous_actor_count', 'popularity_score'], ascending=False).head(15)
    for i, (_, row) in enumerate(stars.iterrows(), 1):
        cast_preview = row['cast'][:60] if pd.notna(row['cast']) else "N/A"
        print(f"{i:2}. {row['title'][:35]:<35} ({int(row['famous_actor_count'])} stars) - {row['popularity_score']:.1f}")
        print(f"    Cast: {cast_preview}...")
    
    # Fresh & Hot (Recent + High Score)
    print("\n🔥 FRESH & HOT (Recently Added Hits):")
    print("-" * 70)
    recent_year = df['year_added'].max()
    fresh = df[(df['year_added'] >= recent_year - 1) & (df['popularity_score'] > 70)].sort_values('popularity_score', ascending=False).head(20)
    for i, (_, row) in enumerate(fresh.iterrows(), 1):
        added = row['date_added'].strftime('%B %Y') if pd.notna(row['date_added']) else 'Unknown'
        print(f"{i:2}. {row['title'][:45]:<45} {row['type']:<10} - Added {added}")
    
    # Hidden Gems (Older but high quality)
    print("\n💎 HIDDEN GEMS (Older Content Worth Watching):")
    print("-" * 70)
    old_year = df['year_added'].max() - 3
    gems = df[(df['year_added'] <= old_year) & (df['popularity_score'] > 70)].sort_values('popularity_score', ascending=False).head(15)
    for i, (_, row) in enumerate(gems.iterrows(), 1):
        year = int(row['release_year']) if pd.notna(row['release_year']) else 'N/A'
        print(f"{i:2}. {row['title'][:45]:<45} ({year}) - {row['popularity_score']:.1f}")
    
    return df


def genre_popularity_analysis(df):
    """Analyze popularity by genre"""
    
    print("\n" + "=" * 90)
    print("🎭 GENRE-SPECIFIC POPULARITY ANALYSIS")
    print("=" * 90)
    
    # Top genres
    all_genres = []
    for genres in df['listed_in'].dropna():
        all_genres.extend([g.strip() for g in genres.split(',')])
    
    top_genres = [g[0] for g in Counter(all_genres).most_common(10)]
    
    for genre in top_genres:
        print(f"\n🎬 TOP 10 IN '{genre.upper()}':")
        print("-" * 70)
        
        genre_content = df[df['listed_in'].str.contains(genre, case=False, na=False)]
        top_in_genre = genre_content.sort_values('popularity_score', ascending=False).head(10)
        
        for i, (_, row) in enumerate(top_in_genre.iterrows(), 1):
            print(f"{i:2}. {row['title'][:50]:<50} ({row['type']:<10}) - {row['popularity_score']:.1f}")


def country_analysis(df):
    """Analyze popularity by country"""
    
    print("\n" + "=" * 90)
    print("🌍 COUNTRY-SPECIFIC POPULARITY")
    print("=" * 90)
    
    countries = ['United States', 'India', 'United Kingdom', 'South Korea', 'Japan']
    
    for country in countries:
        print(f"\n🏆 TOP 10 FROM {country.upper()}:")
        print("-" * 70)
        
        country_content = df[df['country'].str.contains(country, case=False, na=False)]
        top_country = country_content.sort_values('popularity_score', ascending=False).head(10)
        
        for i, (_, row) in enumerate(top_country.iterrows(), 1):
            print(f"{i:2}. {row['title'][:50]:<50} {row['popularity_score']:.1f}")


def create_advanced_visualizations(df):
    """Create comprehensive visualizations"""
    
    print("\n" + "=" * 90)
    print("📊 GENERATING ADVANCED VISUALIZATIONS...")
    print("=" * 90)
    
    # 1. Popularity Distribution
    plt.figure(figsize=(14, 6))
    plt.subplot(1, 2, 1)
    df['popularity_score'].hist(bins=50, color='#E50914', edgecolor='black')
    plt.xlabel('Popularity Score', fontsize=12)
    plt.ylabel('Number of Titles', fontsize=12)
    plt.title('Popularity Score Distribution', fontsize=14, fontweight='bold')
    
    plt.subplot(1, 2, 2)
    movie_scores = df[df['type'] == 'Movie']['popularity_score']
    tv_scores = df[df['type'] == 'TV Show']['popularity_score']
    plt.boxplot([movie_scores, tv_scores], labels=['Movies', 'TV Shows'])
    plt.ylabel('Popularity Score', fontsize=12)
    plt.title('Popularity: Movies vs TV Shows', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('9_popularity_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 9_popularity_distribution.png")
    
    # 2. Top 20 Most Popular
    plt.figure(figsize=(14, 10))
    top_20 = df.sort_values('popularity_score', ascending=False).head(20)
    colors = ['#E50914' if t == 'Movie' else '#221f1f' for t in top_20['type']]
    plt.barh(range(20), top_20['popularity_score'], color=colors)
    plt.yticks(range(20), top_20['title'])
    plt.xlabel('Popularity Score', fontsize=12)
    plt.title('Top 20 Most Popular Netflix Titles', fontsize=16, fontweight='bold')
    plt.gca().invert_yaxis()
    
    # Legend
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='#E50914', label='Movie'),
                      Patch(facecolor='#221f1f', label='TV Show')]
    plt.legend(handles=legend_elements, loc='lower right')
    
    plt.tight_layout()
    plt.savefig('10_top_20_popular.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 10_top_20_popular.png")
    
    # 3. Genre Popularity Heatmap
    plt.figure(figsize=(14, 8))
    
    # Get top genres and their average scores
    genre_scores = []
    all_genres = []
    for genres in df['listed_in'].dropna():
        all_genres.extend([g.strip() for g in genres.split(',')])
    
    top_genres = [g[0] for g in Counter(all_genres).most_common(15)]
    genre_data = []
    
    for genre in top_genres:
        genre_content = df[df['listed_in'].str.contains(genre, case=False, na=False)]
        avg_score = genre_content['popularity_score'].mean()
        count = len(genre_content)
        genre_data.append({'Genre': genre[:30], 'Avg Score': avg_score, 'Count': count})
    
    genre_df = pd.DataFrame(genre_data).sort_values('Avg Score', ascending=False)
    
    plt.barh(genre_df['Genre'], genre_df['Avg Score'], color='#E50914')
    plt.xlabel('Average Popularity Score', fontsize=12)
    plt.title('Average Popularity by Genre', fontsize=16, fontweight='bold')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('11_genre_popularity.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 11_genre_popularity.png")
    
    # 4. Score Components Breakdown
    plt.figure(figsize=(14, 8))
    top_30 = df.sort_values('popularity_score', ascending=False).head(30)
    
    # Stacked bar chart of score components
    x = range(len(top_30))
    plt.barh(x, top_30['recency_score'], label='Recency', color='#E50914')
    plt.barh(x, top_30['star_power_score'], left=top_30['recency_score'], label='Star Power', color='#B20710')
    plt.barh(x, top_30['season_score'], left=top_30['recency_score']+top_30['star_power_score'], 
             label='Multi-Season', color='#831010')
    plt.barh(x, top_30['genre_score'], 
             left=top_30['recency_score']+top_30['star_power_score']+top_30['season_score'],
             label='Genre', color='#5A0A0A')
    
    plt.yticks(x, top_30['title'].str[:35])
    plt.xlabel('Score Components', fontsize=12)
    plt.title('Top 30: Popularity Score Breakdown', fontsize=16, fontweight='bold')
    plt.legend(loc='lower right')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('12_score_breakdown.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 12_score_breakdown.png")
    
    # 5. Release Year vs Popularity
    plt.figure(figsize=(14, 6))
    recent_content = df[df['release_year'] >= 2000]
    year_groups = recent_content.groupby('release_year')['popularity_score'].mean()
    
    plt.plot(year_groups.index, year_groups.values, marker='o', linewidth=2, markersize=6, color='#E50914')
    plt.xlabel('Release Year', fontsize=12)
    plt.ylabel('Average Popularity Score', fontsize=12)
    plt.title('Average Popularity by Release Year (2000+)', fontsize=16, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('13_year_popularity_trend.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: 13_year_popularity_trend.png")
    
    print("\n✅ All advanced visualizations created!")


def export_final_reports(df):
    """Export comprehensive reports"""
    
    print("\n" + "=" * 90)
    print("📄 EXPORTING FINAL REPORTS...")
    print("=" * 90)
    
    # Top 100 Report
    top_100 = df.sort_values('popularity_score', ascending=False).head(100)
    top_100_export = top_100[['title', 'type', 'release_year', 'rating', 'duration', 
                              'listed_in', 'country', 'date_added', 'popularity_score',
                              'famous_actor_count', 'num_seasons', 'cast', 'description']]
    top_100_export.to_csv('TOP_100_POPULAR.csv', index=False)
    print("✓ Saved: TOP_100_POPULAR.csv")
    
    # Movies Only
    top_movies = df[df['type'] == 'Movie'].sort_values('popularity_score', ascending=False).head(50)
    top_movies_export = top_movies[['title', 'release_year', 'rating', 'duration',
                                     'listed_in', 'cast', 'director', 'popularity_score', 'description']]
    top_movies_export.to_csv('TOP_50_MOVIES.csv', index=False)
    print("✓ Saved: TOP_50_MOVIES.csv")
    
    # TV Shows Only
    top_shows = df[df['type'] == 'TV Show'].sort_values('popularity_score', ascending=False).head(50)
    top_shows_export = top_shows[['title', 'release_year', 'rating', 'duration',
                                   'listed_in', 'cast', 'num_seasons', 'popularity_score', 'description']]
    top_shows_export.to_csv('TOP_50_TV_SHOWS.csv', index=False)
    print("✓ Saved: TOP_50_TV_SHOWS.csv")
    
    # Genre Breakdown
    genre_summary = []
    all_genres = []
    for genres in df['listed_in'].dropna():
        all_genres.extend([g.strip() for g in genres.split(',')])
    
    for genre in set(all_genres):
        genre_content = df[df['listed_in'].str.contains(genre, case=False, na=False)]
        genre_summary.append({
            'Genre': genre,
            'Total_Titles': len(genre_content),
            'Avg_Popularity': genre_content['popularity_score'].mean(),
            'Movies': len(genre_content[genre_content['type'] == 'Movie']),
            'TV_Shows': len(genre_content[genre_content['type'] == 'TV Show'])
        })
    
    genre_df = pd.DataFrame(genre_summary).sort_values('Avg_Popularity', ascending=False)
    genre_df.to_csv('GENRE_ANALYSIS.csv', index=False)
    print("✓ Saved: GENRE_ANALYSIS.csv")
    
    print("\n✅ All reports exported!")


if __name__ == "__main__":
    print("\n" + "=" * 90)
    print("🎬 FINAL COMPREHENSIVE ANALYSIS - NO API NEEDED")
    print("=" * 90)
    print("\nThis analysis provides complete insights without requiring external APIs!")
    print("Using advanced proxy methods to identify truly popular content.\n")
    
    # Load data
    df = load_data()
    
    # Run comprehensive analysis
    df = advanced_popularity_analysis(df)
    
    # Genre analysis
    genre_popularity_analysis(df)
    
    # Country analysis
    country_analysis(df)
    
    # Create visualizations
    create_advanced_visualizations(df)
    
    # Export reports
    export_final_reports(df)
    
    print("\n" + "=" * 90)
    print("🎉 PROJECT COMPLETE!")
    print("=" * 90)
    print("\n📊 Generated Files:")
    print("  • 5 new advanced visualizations (PNG)")
    print("  • 4 specialized CSV reports")
    print("  • Comprehensive console analysis")
    print("\n✅ You now have a complete Netflix popularity analysis!")
    print("💡 No API needed - all insights extracted from available data!")
    print("=" * 90)
