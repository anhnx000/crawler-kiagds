#!/usr/bin/env python3
"""
Quick start script for KiaGDS Crawler
Crawl the URL provided in the project context
"""

from crawler import KiaGdsCrawler
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    # URL from the original request
    url = "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128&docId=563305&page=4"
    
    logger.info(f"Starting quick crawl for: {url}")
    logger.info("This will crawl all related documents for HYUNDAI ELANTRA N 2023")
    
    crawler = KiaGdsCrawler()
    
    try:
        crawler.crawl_specific_url(url)
        logger.info("Crawl completed successfully!")
        logger.info(f"Data saved to: ./data/kiagds_data.db")
        logger.info("Run 'python main.py --export' to export to JSON")
        
    except Exception as e:
        logger.error(f"Crawl failed: {e}", exc_info=True)


if __name__ == '__main__':
    main()


