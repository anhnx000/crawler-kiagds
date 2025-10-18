import re
import time
from typing import Dict, List, Optional, Tuple
from bs4 import BeautifulSoup
import requests
import logging
from tqdm import tqdm

from config import BASE_URL, BRANDS, YEARS, MODES
from utils import make_request, parse_html, extract_models_from_select, create_session
from data_storage import DataStorage

logger = logging.getLogger(__name__)


class KiaGdsCrawler:
    """Main crawler class for kiagds.ru website"""
    
    def __init__(self):
        self.session = create_session()
        self.storage = DataStorage()
        self.base_url = BASE_URL
    
    def get_models_for_brand_year(self, brand: str, year: int) -> List[Tuple[str, str]]:
        """
        Get all models for a specific brand and year
        
        Args:
            brand: Brand code (HY or KIA)
            year: Year
            
        Returns:
            List of tuples (model_code, model_name)
        """
        params = {
            'marke': brand,
            'year': year
        }
        
        response = make_request(self.base_url, params=params, session=self.session)
        if not response:
            logger.warning(f"Failed to get models for {brand} {year}")
            return []
        
        soup = parse_html(response.text)
        if not soup:
            return []
        
        # Extract models from select dropdown
        models = extract_models_from_select(soup, 'model')
        logger.info(f"Found {len(models)} models for {brand} {year}")
        
        return models
    
    def get_engines_for_model(self, brand: str, year: int, model_code: str) -> List[Tuple[str, str]]:
        """
        Get all engines for a specific model
        
        Args:
            brand: Brand code
            year: Year
            model_code: Model code
            
        Returns:
            List of tuples (engine_code, engine_name)
        """
        params = {
            'marke': brand,
            'year': year,
            'model': model_code
        }
        
        response = make_request(self.base_url, params=params, session=self.session)
        if not response:
            logger.warning(f"Failed to get engines for {brand} {year} {model_code}")
            return []
        
        soup = parse_html(response.text)
        if not soup:
            return []
        
        # Extract engines from select dropdown
        engines = extract_models_from_select(soup, 'mkb')
        logger.info(f"Found {len(engines)} engines for {brand} {year} {model_code}")
        
        return engines
    
    def get_document_tree(self, brand: str, year: int, model_code: str, engine_code: str, mode: str = 'ETM') -> Optional[BeautifulSoup]:
        """
        Get document tree structure
        
        Args:
            brand: Brand code
            year: Year
            model_code: Model code
            engine_code: Engine code
            mode: Mode (default ETM)
            
        Returns:
            BeautifulSoup object with document tree
        """
        params = {
            'mode': mode,
            'marke': brand,
            'year': year,
            'model': model_code,
            'mkb': engine_code
        }
        
        response = make_request(self.base_url, params=params, session=self.session)
        if not response:
            logger.warning(f"Failed to get document tree for {brand} {year} {model_code} {engine_code}")
            return None
        
        soup = parse_html(response.text)
        return soup
    
    def extract_document_links(self, soup: BeautifulSoup) -> List[Dict]:
        """
        Extract all document links from the tree
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            List of document dictionaries
        """
        documents = []
        
        # Find all links in the navigation tree
        links = soup.find_all('a', href=True)
        
        for link in links:
            href = link.get('href', '')
            text = link.get_text(strip=True)
            
            # Extract docId from URL
            doc_id_match = re.search(r'docId=(\d+)', href)
            if doc_id_match:
                doc_id = doc_id_match.group(1)
                
                # Extract other parameters
                mode_match = re.search(r'mode=(\w+)', href)
                page_match = re.search(r'page=(\d+)', href)
                
                doc_info = {
                    'doc_id': doc_id,
                    'doc_name': text,
                    'url': href if href.startswith('http') else self.base_url + href,
                    'mode': mode_match.group(1) if mode_match else 'ETM',
                    'page': int(page_match.group(1)) if page_match else 1
                }
                
                documents.append(doc_info)
        
        return documents
    
    def get_document_content(self, url: str) -> Optional[Dict]:
        """
        Get content of a specific document page
        
        Args:
            url: Document URL
            
        Returns:
            Dictionary with document content
        """
        response = make_request(url, session=self.session)
        if not response:
            return None
        
        soup = parse_html(response.text)
        if not soup:
            return None
        
        # Extract main content
        content = {
            'html': response.text,
            'text': soup.get_text(separator='\n', strip=True),
            'images': [],
            'tables': []
        }
        
        # Extract images
        images = soup.find_all('img')
        for img in images:
            src = img.get('src', '')
            if src:
                if not src.startswith('http'):
                    src = self.base_url + src
                content['images'].append({
                    'src': src,
                    'alt': img.get('alt', '')
                })
        
        # Extract tables
        tables = soup.find_all('table')
        for idx, table in enumerate(tables):
            table_data = []
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                row_data = [cell.get_text(strip=True) for cell in cells]
                if row_data:
                    table_data.append(row_data)
            
            if table_data:
                content['tables'].append(table_data)
        
        # Get pagination info
        pagination = soup.find_all('a', href=re.compile(r'page=\d+'))
        max_page = 1
        for page_link in pagination:
            page_match = re.search(r'page=(\d+)', page_link.get('href', ''))
            if page_match:
                page_num = int(page_match.group(1))
                max_page = max(max_page, page_num)
        
        content['max_page'] = max_page
        
        return content
    
    def crawl_document_all_pages(self, base_url: str, doc_id: str, engine_id: int, doc_name: str, doc_type: str = 'ETM'):
        """
        Crawl all pages of a document
        
        Args:
            base_url: Base URL pattern
            doc_id: Document ID
            engine_id: Engine ID in database
            doc_name: Document name
            doc_type: Document type
        """
        # First, get the first page to determine total pages
        first_page_content = self.get_document_content(base_url)
        if not first_page_content:
            logger.warning(f"Failed to get first page of document {doc_id}")
            return
        
        max_page = first_page_content.get('max_page', 1)
        logger.info(f"Document {doc_id} has {max_page} pages")
        
        # Save first page
        self.storage.save_document(
            engine_id=engine_id,
            doc_id=doc_id,
            doc_type=doc_type,
            doc_name=doc_name,
            page_number=1,
            content=first_page_content['html'],
            url=base_url
        )
        
        # Crawl remaining pages
        for page in range(2, max_page + 1):
            # Add page parameter to URL
            if '?' in base_url:
                page_url = f"{base_url}&page={page}"
            else:
                page_url = f"{base_url}?page={page}"
            
            page_content = self.get_document_content(page_url)
            if page_content:
                self.storage.save_document(
                    engine_id=engine_id,
                    doc_id=doc_id,
                    doc_type=doc_type,
                    doc_name=doc_name,
                    page_number=page,
                    content=page_content['html'],
                    url=page_url
                )
                logger.info(f"Saved page {page}/{max_page} of document {doc_id}")
            else:
                logger.warning(f"Failed to get page {page} of document {doc_id}")
    
    def crawl_full_website(self):
        """
        Crawl the entire website for all brands, years, models, and documents
        """
        logger.info("Starting full website crawl")
        
        total_brands = len(BRANDS)
        total_years = len(YEARS)
        
        for brand in BRANDS:
            logger.info(f"Crawling brand: {brand}")
            
            for year in tqdm(YEARS, desc=f"Years for {brand}"):
                logger.info(f"Crawling year: {year}")
                
                # Get all models for this brand and year
                models = self.get_models_for_brand_year(brand, year)
                
                for model_code, model_name in tqdm(models, desc=f"Models for {brand} {year}", leave=False):
                    logger.info(f"Crawling model: {model_name} ({model_code})")
                    
                    # Save model to database
                    model_id = self.storage.save_model(brand, year, model_code, model_name)
                    
                    if not model_id:
                        continue
                    
                    # Get all engines for this model
                    engines = self.get_engines_for_model(brand, year, model_code)
                    
                    for engine_code, engine_name in tqdm(engines, desc=f"Engines for {model_name}", leave=False):
                        logger.info(f"Crawling engine: {engine_name} ({engine_code})")
                        
                        # Save engine to database
                        engine_id = self.storage.save_engine(model_id, engine_code, engine_name)
                        
                        if not engine_id:
                            continue
                        
                        # Get document tree
                        doc_soup = self.get_document_tree(brand, year, model_code, engine_code)
                        
                        if not doc_soup:
                            continue
                        
                        # Extract all document links
                        documents = self.extract_document_links(doc_soup)
                        logger.info(f"Found {len(documents)} documents for {engine_name}")
                        
                        # Crawl each document
                        for doc in tqdm(documents, desc=f"Documents for {engine_name}", leave=False):
                            try:
                                self.crawl_document_all_pages(
                                    base_url=doc['url'],
                                    doc_id=doc['doc_id'],
                                    engine_id=engine_id,
                                    doc_name=doc['doc_name'],
                                    doc_type=doc['mode']
                                )
                                self.storage.log_crawl(doc['url'], 'success')
                            except Exception as e:
                                logger.error(f"Error crawling document {doc['doc_id']}: {e}")
                                self.storage.log_crawl(doc['url'], 'error', str(e))
        
        logger.info("Full website crawl completed")
    
    def crawl_specific_url(self, url: str):
        """
        Crawl a specific URL and all its related content
        
        Args:
            url: Specific URL to crawl
        """
        logger.info(f"Crawling specific URL: {url}")
        
        # Parse URL to extract parameters
        import urllib.parse
        parsed = urllib.parse.urlparse(url)
        params = urllib.parse.parse_qs(parsed.query)
        
        brand = params.get('marke', [''])[0]
        year = int(params.get('year', [0])[0])
        model_code = params.get('model', [''])[0]
        engine_code = params.get('mkb', [''])[0]
        doc_id = params.get('docId', [''])[0]
        mode = params.get('mode', ['ETM'])[0]
        
        if not all([brand, year, model_code, engine_code]):
            logger.error("URL missing required parameters")
            return
        
        # Get model name
        models = self.get_models_for_brand_year(brand, year)
        model_name = next((name for code, name in models if code == model_code), f"Model {model_code}")
        
        # Save model
        model_id = self.storage.save_model(brand, year, model_code, model_name)
        
        # Get engine name
        engines = self.get_engines_for_model(brand, year, model_code)
        engine_name = next((name for code, name in engines if code == engine_code), f"Engine {engine_code}")
        
        # Save engine
        engine_id = self.storage.save_engine(model_id, engine_code, engine_name)
        
        # Get document tree and crawl all documents
        doc_soup = self.get_document_tree(brand, year, model_code, engine_code, mode)
        
        if doc_soup:
            documents = self.extract_document_links(doc_soup)
            logger.info(f"Found {len(documents)} documents")
            
            for doc in tqdm(documents, desc="Crawling documents"):
                try:
                    self.crawl_document_all_pages(
                        base_url=doc['url'],
                        doc_id=doc['doc_id'],
                        engine_id=engine_id,
                        doc_name=doc['doc_name'],
                        doc_type=doc['mode']
                    )
                    self.storage.log_crawl(doc['url'], 'success')
                except Exception as e:
                    logger.error(f"Error crawling document {doc['doc_id']}: {e}")
                    self.storage.log_crawl(doc['url'], 'error', str(e))
        
        logger.info("Specific URL crawl completed")


