import json
import sqlite3
import os
from datetime import datetime
from typing import Dict, Any, List
from config import OUTPUT_DIR
import logging

logger = logging.getLogger(__name__)


class DataStorage:
    """Class to handle data storage in JSON and SQLite"""
    
    def __init__(self, db_name: str = 'kiagds_data.db'):
        self.db_path = os.path.join(OUTPUT_DIR, db_name)
        self.json_dir = os.path.join(OUTPUT_DIR, 'json')
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database with tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create models table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS models (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT NOT NULL,
                year INTEGER NOT NULL,
                model_code TEXT NOT NULL,
                model_name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(brand, year, model_code)
            )
        ''')
        
        # Create engines table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS engines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                model_id INTEGER,
                engine_code TEXT NOT NULL,
                engine_name TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (model_id) REFERENCES models (id),
                UNIQUE(model_id, engine_code)
            )
        ''')
        
        # Create documents table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                engine_id INTEGER,
                doc_id TEXT NOT NULL,
                doc_type TEXT,
                doc_name TEXT,
                page_number INTEGER,
                content TEXT,
                url TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (engine_id) REFERENCES engines (id),
                UNIQUE(engine_id, doc_id, page_number)
            )
        ''')
        
        # Create crawl_log table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS crawl_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                status TEXT,
                error_message TEXT,
                crawled_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info(f"Database initialized at {self.db_path}")
    
    def save_model(self, brand: str, year: int, model_code: str, model_name: str) -> int:
        """Save model data and return model ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO models (brand, year, model_code, model_name)
                VALUES (?, ?, ?, ?)
            ''', (brand, year, model_code, model_name))
            
            cursor.execute('''
                SELECT id FROM models WHERE brand = ? AND year = ? AND model_code = ?
            ''', (brand, year, model_code))
            
            model_id = cursor.fetchone()[0]
            conn.commit()
            return model_id
        except Exception as e:
            logger.error(f"Error saving model: {e}")
            return None
        finally:
            conn.close()
    
    def save_engine(self, model_id: int, engine_code: str, engine_name: str) -> int:
        """Save engine data and return engine ID"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO engines (model_id, engine_code, engine_name)
                VALUES (?, ?, ?)
            ''', (model_id, engine_code, engine_name))
            
            cursor.execute('''
                SELECT id FROM engines WHERE model_id = ? AND engine_code = ?
            ''', (model_id, engine_code))
            
            engine_id = cursor.fetchone()[0]
            conn.commit()
            return engine_id
        except Exception as e:
            logger.error(f"Error saving engine: {e}")
            return None
        finally:
            conn.close()
    
    def save_document(self, engine_id: int, doc_id: str, doc_type: str, 
                     doc_name: str, page_number: int, content: str, url: str):
        """Save document data"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO documents 
                (engine_id, doc_id, doc_type, doc_name, page_number, content, url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (engine_id, doc_id, doc_type, doc_name, page_number, content, url))
            
            conn.commit()
            logger.info(f"Saved document {doc_id} page {page_number}")
        except Exception as e:
            logger.error(f"Error saving document: {e}")
        finally:
            conn.close()
    
    def log_crawl(self, url: str, status: str, error_message: str = None):
        """Log crawl attempt"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO crawl_log (url, status, error_message)
                VALUES (?, ?, ?)
            ''', (url, status, error_message))
            
            conn.commit()
        except Exception as e:
            logger.error(f"Error logging crawl: {e}")
        finally:
            conn.close()
    
    def save_to_json(self, data: Dict[Any, Any], filename: str):
        """Save data to JSON file"""
        filepath = os.path.join(self.json_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"Saved JSON to {filepath}")
        except Exception as e:
            logger.error(f"Error saving JSON: {e}")
    
    def get_all_models(self) -> List[Dict]:
        """Get all models from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM models')
        rows = cursor.fetchall()
        
        models = []
        for row in rows:
            models.append({
                'id': row[0],
                'brand': row[1],
                'year': row[2],
                'model_code': row[3],
                'model_name': row[4],
                'created_at': row[5]
            })
        
        conn.close()
        return models


