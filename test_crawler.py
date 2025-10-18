#!/usr/bin/env python3
"""
Test script to verify crawler functionality
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from crawler import KiaGdsCrawler
from data_storage import DataStorage
from utils import make_request, parse_html
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def test_basic_connection():
    """Test basic connection to website"""
    print("\n=== Test 1: Basic Connection ===")
    
    url = "https://kiagds.ru"
    response = make_request(url)
    
    if response:
        print(f"✅ Connection successful: {response.status_code}")
        return True
    else:
        print("❌ Connection failed")
        return False


def test_parse_models():
    """Test parsing models from a page"""
    print("\n=== Test 2: Parse Models ===")
    
    crawler = KiaGdsCrawler()
    models = crawler.get_models_for_brand_year('HY', 2023)
    
    if models:
        print(f"✅ Found {len(models)} models for Hyundai 2023")
        print("Sample models:")
        for code, name in models[:5]:
            print(f"   - {name} ({code})")
        return True
    else:
        print("❌ No models found")
        return False


def test_parse_engines():
    """Test parsing engines for a model"""
    print("\n=== Test 3: Parse Engines ===")
    
    crawler = KiaGdsCrawler()
    
    # First get models
    models = crawler.get_models_for_brand_year('HY', 2023)
    
    if not models:
        print("❌ No models found to test engines")
        return False
    
    # Get first model
    model_code, model_name = models[0]
    print(f"Testing with model: {model_name}")
    
    engines = crawler.get_engines_for_model('HY', 2023, model_code)
    
    if engines:
        print(f"✅ Found {len(engines)} engines for {model_name}")
        print("Sample engines:")
        for code, name in engines[:3]:
            print(f"   - {name} ({code})")
        return True
    else:
        print("❌ No engines found")
        return False


def test_database():
    """Test database operations"""
    print("\n=== Test 4: Database Operations ===")
    
    storage = DataStorage(db_name='test_kiagds.db')
    
    # Test save model
    model_id = storage.save_model('HY', 2023, '9602', 'ELANTRA N(CN7 N)')
    
    if model_id:
        print(f"✅ Model saved with ID: {model_id}")
        
        # Test save engine
        engine_id = storage.save_engine(model_id, '128', 'G 2.0 T-GDI THETA II')
        
        if engine_id:
            print(f"✅ Engine saved with ID: {engine_id}")
            
            # Test save document
            storage.save_document(
                engine_id=engine_id,
                doc_id='563305',
                doc_type='ETM',
                doc_name='Test Document',
                page_number=1,
                content='<html>Test content</html>',
                url='https://test.url'
            )
            
            print("✅ Document saved successfully")
            
            # Cleanup test database
            import os
            os.remove('data/test_kiagds.db')
            print("✅ Test database cleaned up")
            
            return True
    
    print("❌ Database test failed")
    return False


def test_document_extraction():
    """Test document content extraction"""
    print("\n=== Test 5: Document Extraction ===")
    
    crawler = KiaGdsCrawler()
    
    # Test URL from requirements
    test_url = "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128&docId=563305&page=4"
    
    content = crawler.get_document_content(test_url)
    
    if content:
        print(f"✅ Document content extracted")
        print(f"   - Images found: {len(content.get('images', []))}")
        print(f"   - Tables found: {len(content.get('tables', []))}")
        print(f"   - Max pages: {content.get('max_page', 1)}")
        print(f"   - Content length: {len(content.get('html', ''))} chars")
        return True
    else:
        print("❌ Failed to extract document content")
        return False


def run_all_tests():
    """Run all tests"""
    print("=" * 60)
    print("KIAGDS CRAWLER - TEST SUITE")
    print("=" * 60)
    
    results = []
    
    # Run tests
    results.append(("Basic Connection", test_basic_connection()))
    results.append(("Parse Models", test_parse_models()))
    results.append(("Parse Engines", test_parse_engines()))
    results.append(("Database Operations", test_database()))
    results.append(("Document Extraction", test_document_extraction()))
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Crawler is working correctly.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the errors above.")
        return 1


if __name__ == '__main__':
    exit_code = run_all_tests()
    sys.exit(exit_code)



