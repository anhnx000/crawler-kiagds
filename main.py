#!/usr/bin/env python3
"""
KiaGDS Crawler - Main entry point
Crawls technical documentation from kiagds.ru
"""

import argparse
import sys
import logging
from crawler import KiaGdsCrawler
from data_storage import DataStorage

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


def main():
    parser = argparse.ArgumentParser(
        description='Crawl technical documentation from kiagds.ru',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Crawl entire website (all brands, years, models)
  python main.py --full
  
  # Crawl specific URL
  python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128"
  
  # Crawl specific brand and year
  python main.py --brand HY --year 2023
  
  # Export data to JSON
  python main.py --export
        '''
    )
    
    parser.add_argument(
        '--full',
        action='store_true',
        help='Crawl entire website (all brands, years, models)'
    )
    
    parser.add_argument(
        '--url',
        type=str,
        help='Crawl specific URL'
    )
    
    parser.add_argument(
        '--brand',
        type=str,
        choices=['HY', 'KIA'],
        help='Specific brand to crawl (HY=Hyundai, KIA=Kia)'
    )
    
    parser.add_argument(
        '--year',
        type=int,
        help='Specific year to crawl'
    )
    
    parser.add_argument(
        '--model',
        type=str,
        help='Specific model code to crawl'
    )
    
    parser.add_argument(
        '--export',
        action='store_true',
        help='Export database to JSON files'
    )
    
    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    crawler = KiaGdsCrawler()
    
    try:
        if args.full:
            logger.info("Starting full website crawl...")
            crawler.crawl_full_website()
            
        elif args.url:
            logger.info(f"Crawling specific URL: {args.url}")
            crawler.crawl_specific_url(args.url)
            
        elif args.brand and args.year:
            logger.info(f"Crawling {args.brand} {args.year}")
            crawl_brand_year(crawler, args.brand, args.year, args.model)
            
        elif args.export:
            logger.info("Exporting data to JSON...")
            export_to_json(crawler.storage)
            
        else:
            parser.print_help()
            sys.exit(1)
        
        logger.info("Crawl completed successfully!")
        
    except KeyboardInterrupt:
        logger.info("Crawl interrupted by user")
        sys.exit(0)
        
    except Exception as e:
        logger.error(f"Crawl failed with error: {e}", exc_info=True)
        sys.exit(1)


def crawl_brand_year(crawler: KiaGdsCrawler, brand: str, year: int, model_code: str = None):
    """
    Crawl specific brand and year
    
    Args:
        crawler: KiaGdsCrawler instance
        brand: Brand code
        year: Year
        model_code: Optional specific model code
    """
    logger.info(f"Crawling brand {brand} year {year}")
    
    models = crawler.get_models_for_brand_year(brand, year)
    
    if model_code:
        models = [(code, name) for code, name in models if code == model_code]
    
    for model_code, model_name in models:
        logger.info(f"Crawling model: {model_name} ({model_code})")
        
        model_id = crawler.storage.save_model(brand, year, model_code, model_name)
        
        if not model_id:
            continue
        
        engines = crawler.get_engines_for_model(brand, year, model_code)
        
        for engine_code, engine_name in engines:
            logger.info(f"Crawling engine: {engine_name} ({engine_code})")
            
            engine_id = crawler.storage.save_engine(model_id, engine_code, engine_name)
            
            if not engine_id:
                continue
            
            doc_soup = crawler.get_document_tree(brand, year, model_code, engine_code)
            
            if not doc_soup:
                continue
            
            documents = crawler.extract_document_links(doc_soup)
            
            for doc in documents:
                try:
                    crawler.crawl_document_all_pages(
                        base_url=doc['url'],
                        doc_id=doc['doc_id'],
                        engine_id=engine_id,
                        doc_name=doc['doc_name'],
                        doc_type=doc['mode']
                    )
                    crawler.storage.log_crawl(doc['url'], 'success')
                except Exception as e:
                    logger.error(f"Error crawling document {doc['doc_id']}: {e}")
                    crawler.storage.log_crawl(doc['url'], 'error', str(e))


def export_to_json(storage: DataStorage):
    """
    Export database to JSON files
    
    Args:
        storage: DataStorage instance
    """
    import sqlite3
    import json
    import os
    from config import OUTPUT_DIR
    
    conn = sqlite3.connect(storage.db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Export models
    cursor.execute('SELECT * FROM models')
    models = [dict(row) for row in cursor.fetchall()]
    storage.save_to_json(models, 'models.json')
    
    # Export engines
    cursor.execute('SELECT * FROM engines')
    engines = [dict(row) for row in cursor.fetchall()]
    storage.save_to_json(engines, 'engines.json')
    
    # Export documents
    cursor.execute('SELECT * FROM documents')
    documents = [dict(row) for row in cursor.fetchall()]
    storage.save_to_json(documents, 'documents.json')
    
    # Export crawl log
    cursor.execute('SELECT * FROM crawl_log')
    crawl_log = [dict(row) for row in cursor.fetchall()]
    storage.save_to_json(crawl_log, 'crawl_log.json')
    
    conn.close()
    
    logger.info(f"Data exported to {os.path.join(OUTPUT_DIR, 'json')}")
    logger.info(f"Total models: {len(models)}")
    logger.info(f"Total engines: {len(engines)}")
    logger.info(f"Total documents: {len(documents)}")


if __name__ == '__main__':
    main()


