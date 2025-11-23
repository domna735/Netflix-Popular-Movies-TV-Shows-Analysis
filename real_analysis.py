"""
Real Popularity Analysis with TMDb Data
Comprehensive analysis using REAL popularity metrics from millions of users
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import Counter

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)

def load_enriched_data():
    """Load TMDb-enriched Netflix data"""
    try:
        df = pd.read_csv('netflix_enriched.csv')
        df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
        print(f"✓ Loaded {len(df)} titles with TMDb data")
        print(f"✓ Matched titles: {df['tmdb_matched'].sum()} ({df['tmdb_matched'].sum()/len(df)*100:.1f}%)")
        return df
    except FileNotFoundError:
        print("❌ Error: netflix_enriched.csv not found!")
        print("Please run netflix_with_tmdb.py first to enrich the data.")
        exit(1)


def analyze_real_popularity(df):
    """Analyze with REAL TMDb popularity data"""
    
    # Filter to matched titles only
    matched = df[df['tmdb_matched'] == True].copy()
    
    print("\n" + "=" * 90)
    print("🎬 REAL POPULARITY ANALYSIS - TMDb Data")
    print("=" * 90)
    print(f"\nAnalyzing {len(matched)} titles with real popularity data\n")
    
    # === TOP 50 MOST POPULAR (Real Data) ===
    print("=" * 90)
    print("🔥 TOP 50 MOST POPULAR NETFLIX TITLES (Real TMDb Popularity)")
    print("=" * 90)
    
    top_50 = matched.sort_values('tmdb_popularity', ascending=False).head(50)
    
    print(f"\n{'Rank':<5} {'Title':<42} {'Type':<10} {'Popularity':<12} {'Rating':<8} {'Votes'}")
    print("-" * 95)
    
    for rank, (_, row) in enumerate(top_50.iterrows(), 1):
        title = row['title'][:40]
        print(f"{rank:<5} {title:<42} {row['type']:<10} {row['tmdb_popularity']:<12.1f} "
              f"{row['tmdb_vote_average']:<8.1f} {int(row['tmdb_vote_count']):>6}")
    
    # === HIGHEST RATED (Quality) ===
    print("\n" + "=" * 90)
    print("⭐ TOP 30 HIGHEST RATED (Minimum 1000 votes for credibility)")
    print("=" * 90)
    
    credible = matched[matched['tmdb_vote_count'] >= 1000].copy()
    top_rated = credible.sort_values('tmdb_vote_average', ascending=False).head(30)
    
    print(f"\n{'Rank':<5} {'Title':<42} {'Type':<10} {'Rating':<8} {'Votes':<8} {'Pop'}")
    print("-" * 95)
    
    for rank, (_, row) in enumerate(top_rated.iterrows(), 1):
        title = row['title'][:40]
        print(f"{rank:<5} {title:<42} {row['type']:<10} {row['tmdb_vote_average']:<8.1f} "
              f"{int(row['tmdb_vote_count']):<8} {row['tmdb_popularity']:.1f}")
    
    # === HIDDEN GEMS ===
    print("\n" + "=" * 90)
    print("💎 HIDDEN GEMS (High rating but lower popularity)")
    print("=" * 90)
    
    gems = credible[(credible['tmdb_vote_average'] >= 7.5) & 
                    (credible['tmdb_popularity'] < 20)].sort_values('tmdb_vote_average', ascending=False).head(25)
    
    print(f"\n{'Title':<45} {'Type':<10} {'Rating':<8} {'Votes':<8} {'Year'}")
    print("-" * 90)
    
    for _, row in gems.iterrows():
        title = row['title'][:43]
        year = int(row['release_year']) if pd.notna(row['release_year']) else 'N/A'
        print(f"{title:<45} {row['type']:<10} {row['tmdb_vote_average']:<8.1f} "
              f"{int(row['tmdb_vote_count']):<8} {year}")
    
    # === MOST DISCUSSED (High vote counts) ===
    print("\n" + "=" * 90)
    print("💬 MOST DISCUSSED (Highest number of ratings)")
    print("=" * 90)
    
    discussed = matched.sort_values('tmdb_vote_count', ascending=False).head(30)
    
    print(f"\n{'Rank':<5} {'Title':<42} {'Type':<10} {'Votes':<10} {'Rating':<8} {'Pop'}")
    print("-" * 95)
    
    for rank, (_, row) in enumerate(discussed.iterrows(), 1):
        title = row['title'][:40]
        print(f"{rank:<5} {title:<42} {row['type']:<10} {int(row['tmdb_vote_count']):<10} "
              f"{row['tmdb_vote_average']:<8.1f} {row['tmdb_popularity']:.1f}")
    
    return matched


def category_analysis(df):
    """Analyze by categories"""
    
    print("\n" + "=" * 90)
    print("📊 CATEGORY ANALYSIS")
    print("=" * 90)
    
    # Top Movies
    print("\n🎬 TOP 25 MOVIES (by TMDb popularity):")
    print("-" * 75)
    movies = df[(df['type'] == 'Movie') & (df['tmdb_matched'] == True)].sort_values('tmdb_popularity', ascending=False).head(25)
    for i, (_, row) in enumerate(movies.iterrows(), 1):
        year = int(row['release_year']) if pd.notna(row['release_year']) else 'N/A'
        print(f"{i:2}. {row['title'][:45]:<45} ({year}) Pop:{row['tmdb_popularity']:>6.1f} ⭐{row['tmdb_vote_average']:.1f}")
    
    # Top TV Shows
    print("\n📺 TOP 25 TV SHOWS (by TMDb popularity):")
    print("-" * 75)
    shows = df[(df['type'] == 'TV Show') & (df['tmdb_matched'] == True)].sort_values('tmdb_popularity', ascending=False).head(25)
    for i, (_, row) in enumerate(shows.iterrows(), 1):
        year = int(row['release_year']) if pd.notna(row['release_year']) else 'N/A'
        print(f"{i:2}. {row['title'][:45]:<45} ({year}) Pop:{row['tmdb_popularity']:>6.1f} ⭐{row['tmdb_vote_average']:.1f}")
    
    # Top Rated Movies
    print("\n🏆 TOP 20 HIGHEST RATED MOVIES (min 500 votes):")
    print("-" * 75)
    rated_movies = df[(df['type'] == 'Movie') & (df['tmdb_vote_count'] >= 500)].sort_values('tmdb_vote_average', ascending=False).head(20)
    for i, (_, row) in enumerate(rated_movies.iterrows(), 1):
        print(f"{i:2}. {row['title'][:50]:<50} ⭐{row['tmdb_vote_average']:.1f} ({int(row['tmdb_vote_count'])} votes)")
    
    # Top Rated TV Shows
    print("\n🏆 TOP 20 HIGHEST RATED TV SHOWS (min 500 votes):")
    print("-" * 75)
    rated_shows = df[(df['type'] == 'TV Show') & (df['tmdb_vote_count'] >= 500)].sort_values('tmdb_vote_average', ascending=False).head(20)
    for i, (_, row) in enumerate(rated_shows.iterrows(), 1):
        print(f"{i:2}. {row['title'][:50]:<50} ⭐{row['tmdb_vote_average']:.1f} ({int(row['tmdb_vote_count'])} votes)")


def create_real_visualizations(df):
    """Create visualizations with real TMDb data"""
    
    print("\n" + "=" * 90)
    print("📊 GENERATING VISUALIZATIONS WITH REAL DATA...")
    print("=" * 90)
    
    matched = df[df['tmdb_matched'] == True].copy()
    
    # 1. Top 30 Most Popular
    plt.figure(figsize=(14, 10))
    top_30 = matched.sort_values('tmdb_popularity', ascending=False).head(30)
    colors = ['#E50914' if t == 'Movie' else '#221f1f' for t in top_30['type']]
    
    plt.barh(range(30), top_30['tmdb_popularity'], color=colors)
    plt.yticks(range(30), [f"{title[:35]}" for title in top_30['title']])
    plt.xlabel('TMDb Popularity Score', fontsize=12)
    plt.title('Top 30 Most Popular Netflix Titles (Real TMDb Data)', fontsize=16, fontweight='bold')
    plt.gca().invert_yaxis()
    
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='#E50914', label='Movie'),
                      Patch(facecolor='#221f1f', label='TV Show')]
    plt.legend(handles=legend_elements, loc='lower right')
    
    plt.tight_layout()
    plt.savefig('REAL_1_top_30_popular.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: REAL_1_top_30_popular.png")
    
    # 2. Popularity vs Rating Scatter
    plt.figure(figsize=(14, 8))
    movies = matched[matched['type'] == 'Movie']
    shows = matched[matched['type'] == 'TV Show']
    
    plt.scatter(movies['tmdb_popularity'], movies['tmdb_vote_average'], 
                alpha=0.6, s=50, c='#E50914', label='Movies')
    plt.scatter(shows['tmdb_popularity'], shows['tmdb_vote_average'], 
                alpha=0.6, s=50, c='#221f1f', label='TV Shows')
    
    plt.xlabel('TMDb Popularity', fontsize=12)
    plt.ylabel('TMDb Rating (0-10)', fontsize=12)
    plt.title('Popularity vs Quality: TMDb Data', fontsize=16, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('REAL_2_popularity_vs_rating.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: REAL_2_popularity_vs_rating.png")
    
    # 3. Top Rated Distribution
    plt.figure(figsize=(14, 6))
    
    plt.subplot(1, 2, 1)
    credible = matched[matched['tmdb_vote_count'] >= 100]
    plt.hist(credible['tmdb_vote_average'], bins=30, color='#E50914', edgecolor='black')
    plt.xlabel('TMDb Rating', fontsize=12)
    plt.ylabel('Number of Titles', fontsize=12)
    plt.title('Rating Distribution (100+ votes)', fontsize=14, fontweight='bold')
    plt.axvline(credible['tmdb_vote_average'].mean(), color='yellow', linestyle='--', 
                linewidth=2, label=f'Mean: {credible["tmdb_vote_average"].mean():.2f}')
    plt.legend()
    
    plt.subplot(1, 2, 2)
    plt.hist(np.log10(matched['tmdb_vote_count']+1), bins=30, color='#221f1f', edgecolor='black')
    plt.xlabel('Log10(Vote Count)', fontsize=12)
    plt.ylabel('Number of Titles', fontsize=12)
    plt.title('Vote Count Distribution', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('REAL_3_rating_distribution.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: REAL_3_rating_distribution.png")
    
    # 4. Release Year Trends
    plt.figure(figsize=(14, 6))
    recent = matched[matched['release_year'] >= 2000].copy()
    year_data = recent.groupby('release_year').agg({
        'tmdb_popularity': 'mean',
        'tmdb_vote_average': 'mean'
    })
    
    fig, ax1 = plt.subplots(figsize=(14, 6))
    
    ax1.plot(year_data.index, year_data['tmdb_popularity'], 
             marker='o', linewidth=2, markersize=6, color='#E50914', label='Avg Popularity')
    ax1.set_xlabel('Release Year', fontsize=12)
    ax1.set_ylabel('Average Popularity', fontsize=12, color='#E50914')
    ax1.tick_params(axis='y', labelcolor='#E50914')
    
    ax2 = ax1.twinx()
    ax2.plot(year_data.index, year_data['tmdb_vote_average'], 
             marker='s', linewidth=2, markersize=6, color='#221f1f', label='Avg Rating')
    ax2.set_ylabel('Average Rating', fontsize=12, color='#221f1f')
    ax2.tick_params(axis='y', labelcolor='#221f1f')
    
    plt.title('Content Quality & Popularity Trends (2000+)', fontsize=16, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('REAL_4_year_trends.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: REAL_4_year_trends.png")
    
    print("\n✅ All visualizations created with real TMDb data!")


def export_final_reports(df):
    """Export comprehensive reports with real data"""
    
    print("\n" + "=" * 90)
    print("📄 EXPORTING FINAL REPORTS...")
    print("=" * 90)
    
    matched = df[df['tmdb_matched'] == True].copy()
    
    # Top 100 by Popularity
    top_100_pop = matched.sort_values('tmdb_popularity', ascending=False).head(100)
    top_100_pop.to_csv('REAL_TOP_100_POPULAR.csv', index=False)
    print("✓ Saved: REAL_TOP_100_POPULAR.csv")
    
    # Top 100 by Rating (credible)
    credible = matched[matched['tmdb_vote_count'] >= 500]
    top_100_rated = credible.sort_values('tmdb_vote_average', ascending=False).head(100)
    top_100_rated.to_csv('REAL_TOP_100_RATED.csv', index=False)
    print("✓ Saved: REAL_TOP_100_RATED.csv")
    
    # Most Discussed (vote counts)
    most_discussed = matched.sort_values('tmdb_vote_count', ascending=False).head(100)
    most_discussed.to_csv('REAL_MOST_DISCUSSED.csv', index=False)
    print("✓ Saved: REAL_MOST_DISCUSSED.csv")
    
    # Full enriched dataset
    df.to_csv('REAL_FULL_ENRICHED_DATA.csv', index=False)
    print("✓ Saved: REAL_FULL_ENRICHED_DATA.csv (all 8,807 titles)")
    
    print("\n✅ All reports with real TMDb data exported!")


def validate_proxy_vs_real(df):
    """Validate proxy popularity against REAL TMDb data and create comparison outputs"""
    print("\n" + "=" * 90)
    print("🧪 VALIDATION: PROXY VS REAL POPULARITY")
    print("=" * 90)

    # Load proxy scores if available
    try:
        proxy = pd.read_csv('netflix_proxy_popularity.csv')
    except FileNotFoundError:
        print("❌ netflix_proxy_popularity.csv not found. Skipping validation step.")
        return None

    # Minimal columns needed from proxy file
    proxy_cols = [c for c in proxy.columns if c in {
        'show_id','title','type','release_year','popularity_score'
    }]
    proxy = proxy[proxy_cols].rename(columns={'popularity_score': 'proxy_score'})

    # Merge on title and release_year for robustness (show_id may differ)
    key_cols = ['title','release_year']
    merged = pd.merge(df, proxy, on=key_cols, how='inner', suffixes=('', '_proxy'))
    merged = merged[merged['tmdb_matched'] == True].copy()

    if merged.empty:
        print("❌ Could not merge datasets for validation. Skipping.")
        return None

    # Normalize TMDb popularity to 0-100 percentile to compare with proxy 0-100
    merged['tmdb_pop_percentile'] = merged['tmdb_popularity'].rank(pct=True) * 100.0

    # Basic metrics
    pearson = merged[['proxy_score','tmdb_pop_percentile']].corr(method='pearson').iloc[0,1]
    spearman = merged[['proxy_score','tmdb_pop_percentile']].corr(method='spearman').iloc[0,1]

    # Errors (both on 0-100 scale now)
    mae = np.abs(merged['proxy_score'] - merged['tmdb_pop_percentile']).mean()
    rmse = np.sqrt(((merged['proxy_score'] - merged['tmdb_pop_percentile'])**2).mean())

    # Precision@K (overlap between top-K lists)
    def precision_at_k(k=100):
        topk_proxy = set(merged.sort_values('proxy_score', ascending=False).head(k).index)
        topk_real = set(merged.sort_values('tmdb_pop_percentile', ascending=False).head(k).index)
        overlap = len(topk_proxy & topk_real)
        return overlap / k

    p_at_50 = precision_at_k(50)
    p_at_100 = precision_at_k(100)

    # Print summary
    print(f"\nCorrelation (Pearson): {pearson:.3f}")
    print(f"Correlation (Spearman rank): {spearman:.3f}")
    print(f"MAE (0-100 scale): {mae:.2f}")
    print(f"RMSE (0-100 scale): {rmse:.2f}")
    print(f"Precision@50 overlap: {p_at_50*100:.1f}%")
    print(f"Precision@100 overlap: {p_at_100*100:.1f}%")

    # Export merged comparison
    out_cols = ['title','type','release_year','proxy_score','tmdb_popularity','tmdb_pop_percentile',
                'tmdb_vote_average','tmdb_vote_count']
    merged[out_cols].sort_values('tmdb_popularity', ascending=False).to_csv('PROXY_REAL_COMPARISON.csv', index=False)
    print("✓ Saved: PROXY_REAL_COMPARISON.csv (merged proxy vs real)")

    # Scatter plot: Proxy vs Real (percentile)
    plt.figure(figsize=(10, 8))
    plt.scatter(merged['proxy_score'], merged['tmdb_pop_percentile'], alpha=0.5, c='#E50914', edgecolor='k', linewidth=0.2)
    z = np.polyfit(merged['proxy_score'], merged['tmdb_pop_percentile'], 1)
    p = np.poly1d(z)
    xs = np.linspace(0, 100, 200)
    plt.plot(xs, p(xs), color='#221f1f', linestyle='--', linewidth=2, label='Trend line')
    plt.xlabel('Proxy Popularity Score (0-100)')
    plt.ylabel('TMDb Popularity Percentile (0-100)')
    plt.title('Proxy vs Real Popularity (Percentile)', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig('REAL_5_proxy_vs_real.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: REAL_5_proxy_vs_real.png")

    # Save metrics
    metrics = pd.DataFrame([
        {
            'pearson_correlation': pearson,
            'spearman_correlation': spearman,
            'mae_0_100': mae,
            'rmse_0_100': rmse,
            'precision_at_50': p_at_50,
            'precision_at_100': p_at_100,
            'samples_compared': len(merged)
        }
    ])
    metrics.to_csv('PROXY_REAL_VALIDATION.csv', index=False)
    print("✓ Saved: PROXY_REAL_VALIDATION.csv (summary metrics)")

    return {
        'pearson': pearson,
        'spearman': spearman,
        'mae': mae,
        'rmse': rmse,
        'p_at_50': p_at_50,
        'p_at_100': p_at_100,
        'count': len(merged)
    }


if __name__ == "__main__":
    print("\n" + "=" * 90)
    print("🎬 COMPREHENSIVE ANALYSIS WITH REAL TMDB POPULARITY DATA")
    print("=" * 90)
    print("\nUsing real data from millions of TMDb users!\n")
    
    # Load enriched data
    df = load_enriched_data()
    
    # Analyze real popularity
    matched_df = analyze_real_popularity(df)
    
    # Category analysis
    category_analysis(df)
    
    # Create visualizations
    create_real_visualizations(df)
    
    # Export reports
    export_final_reports(df)

    # Validate proxy vs real popularity if proxy scores are available
    validate_proxy_vs_real(df)
    
    print("\n" + "=" * 90)
    print("🎉 ANALYSIS COMPLETE WITH REAL DATA!")
    print("=" * 90)
    print("\n✅ You now have comprehensive Netflix popularity analysis")
    print("✅ Based on REAL user ratings from millions of people")
    print("✅ Professional visualizations and detailed reports")
    print("\n💡 Check the generated CSV files and PNG images!")
    print("=" * 90)
