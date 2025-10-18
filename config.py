import os
from dotenv import load_dotenv

load_dotenv()

# Website configuration
BASE_URL = os.getenv('BASE_URL', 'https://kiagds.ru')
KIAGDS_USERNAME = os.getenv('KIAGDS_USERNAME', '')
KIAGDS_PASSWORD = os.getenv('KIAGDS_PASSWORD', '')

# Crawl settings
DELAY_BETWEEN_REQUESTS = float(os.getenv('DELAY_BETWEEN_REQUESTS', '1'))
MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
TIMEOUT = int(os.getenv('TIMEOUT', '30'))

# Output settings
OUTPUT_DIR = os.getenv('OUTPUT_DIR', './data')
SAVE_FORMAT = os.getenv('SAVE_FORMAT', 'json')

# Crawl parameters
BRANDS = ['HY', 'KIA']  # HYUNDAI and KIA
YEARS = list(range(1995, 2027))  # From 1995 to 2026
MODES = ['ETM']  # Electronic Technical Manual

# Headers for requests
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
    'Cache-Control': 'max-age=0',
}

# Create output directory if not exists
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(os.path.join(OUTPUT_DIR, 'json'), exist_ok=True)
os.makedirs(os.path.join(OUTPUT_DIR, 'html'), exist_ok=True)
os.makedirs(os.path.join(OUTPUT_DIR, 'images'), exist_ok=True)


