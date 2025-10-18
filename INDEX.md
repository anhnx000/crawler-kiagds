# 📚 KiaGDS Crawler - File Index

## 📖 Documentation Files (Đọc theo thứ tự)

1. **[QUICK_START.md](QUICK_START.md)** ⭐ **BẮT ĐẦU TẠI ĐÂY**
   - Hướng dẫn bắt đầu nhanh trong 5 phút
   - Setup, test, và crawl đầu tiên
   - Use cases và troubleshooting

2. **[README.md](README.md)** 📘 **TÀI LIỆU CHÍNH**
   - Tổng quan về project
   - Tính năng đầy đủ
   - Hướng dẫn sử dụng chi tiết
   - Examples và best practices

3. **[SETUP.md](SETUP.md)** ⚙️ **HƯỚNG DẪN CÀI ĐẶT**
   - Chi tiết các bước cài đặt
   - Cấu trúc output
   - Troubleshooting

4. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** 📊 **TỔNG QUAN DỰ ÁN**
   - Kiến trúc hệ thống
   - Database schema
   - Phân tích trang web
   - Kế hoạch mở rộng

## 🐍 Python Files (Core)

### Main Scripts

1. **[main.py](main.py)** - CLI chính
   ```bash
   python main.py --help
   ```

2. **[quick_start.py](quick_start.py)** - Quick start script
   ```bash
   python quick_start.py
   ```

3. **[test_crawler.py](test_crawler.py)** - Test suite
   ```bash
   python test_crawler.py
   ```

4. **[view_data.py](view_data.py)** - Data viewer
   ```bash
   python view_data.py summary
   ```

### Core Modules

5. **[crawler.py](crawler.py)** - Crawler chính
   - `KiaGdsCrawler` class
   - Methods: `crawl_full_website()`, `crawl_specific_url()`

6. **[data_storage.py](data_storage.py)** - Database management
   - `DataStorage` class
   - SQLite operations và JSON export

7. **[utils.py](utils.py)** - Utilities
   - HTTP requests
   - HTML parsing
   - Helper functions

8. **[config.py](config.py)** - Configuration
   - Settings và constants
   - Environment variables

9. **[__init__.py](__init__.py)** - Package init

## 📝 Configuration Files

1. **[requirements.txt](requirements.txt)** - Python dependencies
   ```bash
   pip install -r requirements.txt
   ```

2. **[.env.example](.env.example)** - Environment template
   ```bash
   cp .env.example .env
   ```

3. **[.gitignore](.gitignore)** - Git ignore rules

## 🔧 Shell Scripts

1. **[run_example.sh](run_example.sh)** - Interactive shell script
   ```bash
   ./run_example.sh
   ```

## 📁 Output Structure

```
data/
├── kiagds_data.db       # SQLite database
├── json/                # JSON exports
│   ├── models.json
│   ├── engines.json
│   ├── documents.json
│   └── crawl_log.json
├── html/                # HTML files (optional)
└── images/              # Images (optional)
```

## 🚀 Quick Commands Cheat Sheet

### Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Testing

```bash
python test_crawler.py
```

### Crawling

```bash
# Quick start
python quick_start.py

# Specific URL
python main.py --url "URL"

# By brand/year
python main.py --brand HY --year 2023

# Full website (warning: very long!)
python main.py --full
```

### Viewing Data

```bash
# Summary
python view_data.py summary

# Models
python view_data.py models

# Engines
python view_data.py engines [model_id]

# Documents
python view_data.py documents [engine_id] [limit]
```

### Exporting

```bash
python main.py --export
```

## 📊 Workflow Diagram

```
1. Setup
   └─> pip install -r requirements.txt

2. Test
   └─> python test_crawler.py

3. Crawl
   ├─> python quick_start.py (quick)
   ├─> python main.py --url "URL" (specific)
   ├─> python main.py --brand HY --year 2023 (by filter)
   └─> python main.py --full (all)

4. View
   ├─> python view_data.py summary
   └─> python main.py --export

5. Analyze
   ├─> SQLite browser
   ├─> JSON viewer
   └─> Custom Python scripts
```

## 🎯 Use Case Guide

### Use Case 1: Tôi muốn crawl một model cụ thể

```bash
# 1. Find URL of the model on kiagds.ru
# 2. Run:
python main.py --url "YOUR_URL"
```

### Use Case 2: Tôi muốn crawl tất cả models một năm

```bash
python main.py --brand HY --year 2023
```

### Use Case 3: Tôi muốn xem dữ liệu đã crawl

```bash
python view_data.py summary
python main.py --export
```

### Use Case 4: Tôi muốn phân tích dữ liệu

```python
# Create custom script
import sqlite3
conn = sqlite3.connect('data/kiagds_data.db')
# Your analysis code
```

### Use Case 5: Tôi cần backup dữ liệu

```bash
# Export to JSON
python main.py --export

# Copy database
cp data/kiagds_data.db backup_$(date +%Y%m%d).db
```

## 🔍 File Dependencies

```
main.py
├── crawler.py
│   ├── config.py
│   ├── utils.py
│   └── data_storage.py
└── requirements.txt

quick_start.py
└── crawler.py (same as above)

view_data.py
├── config.py
└── data_storage.py

test_crawler.py
├── crawler.py
├── data_storage.py
└── utils.py
```

## 📌 Important Notes

1. **Start with**: [QUICK_START.md](QUICK_START.md)
2. **For details**: [README.md](README.md)
3. **For setup help**: [SETUP.md](SETUP.md)
4. **For architecture**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
5. **For navigation**: This file (INDEX.md)

## ✅ Checklist

- [ ] Đọc [QUICK_START.md](QUICK_START.md)
- [ ] Cài đặt dependencies: `pip install -r requirements.txt`
- [ ] Chạy test: `python test_crawler.py`
- [ ] Crawl đầu tiên: `python quick_start.py`
- [ ] Xem dữ liệu: `python view_data.py summary`
- [ ] Export JSON: `python main.py --export`
- [ ] Đọc [README.md](README.md) để hiểu sâu hơn
- [ ] Custom crawler theo nhu cầu

---

**Happy Crawling! 🕷️**

_Để bắt đầu ngay, mở [QUICK_START.md](QUICK_START.md)_



