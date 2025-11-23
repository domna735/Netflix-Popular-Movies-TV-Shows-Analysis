"""
TMDb API Configuration
Get your free API key from: https://www.themoviedb.org/settings/api
"""

# Replace 'your_api_key_here' with your actual TMDb API key
TMDB_API_KEY = '4cad63158b3e6ec64d6d9ac7ad5719f8'

# API settings
TMDB_BASE_URL = 'https://api.themoviedb.org/3'
REQUESTS_PER_SECOND = 4  # TMDb allows ~40 requests per 10 seconds

# Instructions to get API key:
# 1. Sign up at https://www.themoviedb.org/signup
# 2. Go to Settings → API
# 3. Click "Request an API Key"
# 4. Choose "Developer"
# 5. Fill out the form (can use dummy data for personal use)
# 6. Copy your API key and paste it above
