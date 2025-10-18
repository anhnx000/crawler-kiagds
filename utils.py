import time
import logging
import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict, Any
from config import HEADERS, MAX_RETRIES, TIMEOUT, DELAY_BETWEEN_REQUESTS

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('crawler.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def make_request(url: str, params: Optional[Dict] = None, session: Optional[requests.Session] = None) -> Optional[requests.Response]:
    """
    Make HTTP request with retry logic
    
    Args:
        url: URL to request
        params: Query parameters
        session: Requests session object
        
    Returns:
        Response object or None if failed
    """
    if session is None:
        session = requests.Session()
    
    for attempt in range(MAX_RETRIES):
        try:
            response = session.get(
                url,
                params=params,
                headers=HEADERS,
                timeout=TIMEOUT
            )
            
            if response.status_code == 200:
                time.sleep(DELAY_BETWEEN_REQUESTS)
                return response
            else:
                logger.warning(f"Request failed with status {response.status_code}: {url}")
                
        except requests.RequestException as e:
            logger.error(f"Request error on attempt {attempt + 1}/{MAX_RETRIES}: {e}")
            time.sleep(DELAY_BETWEEN_REQUESTS * (attempt + 1))
    
    return None


def parse_html(html_content: str) -> Optional[BeautifulSoup]:
    """
    Parse HTML content using BeautifulSoup
    
    Args:
        html_content: HTML string
        
    Returns:
        BeautifulSoup object or None
    """
    try:
        soup = BeautifulSoup(html_content, 'lxml')
        return soup
    except Exception as e:
        logger.error(f"Error parsing HTML: {e}")
        return None


def extract_models_from_select(soup: BeautifulSoup, select_name: str) -> list:
    """
    Extract options from select element
    
    Args:
        soup: BeautifulSoup object
        select_name: Name of select element
        
    Returns:
        List of tuples (value, text)
    """
    models = []
    select_element = soup.find('select', {'name': select_name})
    
    if select_element:
        options = select_element.find_all('option')
        for option in options:
            value = option.get('value', '')
            text = option.get_text(strip=True)
            if value:
                models.append((value, text))
    
    return models


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename by removing invalid characters
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename
    """
    invalid_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    return filename


def create_session() -> requests.Session:
    """
    Create a requests session with custom headers
    
    Returns:
        Requests session object
    """
    session = requests.Session()
    session.headers.update(HEADERS)
    return session


