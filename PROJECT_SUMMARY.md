# Tổng kết Project KiaGDS Crawler

## 📋 Thông tin dự án

**Tên project**: KiaGDS Crawler
**Mục đích**: Crawl toàn bộ tài liệu kỹ thuật từ trang web kiagds.ru
**Ngôn ngữ**: Python 3
**Database**: SQLite + JSON export

## 🎯 Chức năng đã hoàn thành

### ✅ Core Features

1. **Crawler Module** (`crawler.py`)
   - Crawl toàn bộ website hoặc URL cụ thể
   - Tự động phát hiện và duyệt qua tất cả các nhánh:
     - Brands (HY, KIA)
     - Years (1995-2026)
     - Models
     - Engines
     - Documents
     - Pages (tự động phát hiện số trang)

2. **Data Storage** (`data_storage.py`)
   - SQLite database với 4 bảng:
     - `models`: Thông tin xe
     - `engines`: Thông tin động cơ
     - `documents`: Tài liệu chi tiết
     - `crawl_log`: Log quá trình crawl
   - Export sang JSON

3. **Utilities** (`utils.py`)
   - HTTP request với retry logic
   - HTML parsing
   - Error handling
   - Logging

4. **Configuration** (`config.py`)
   - Cấu hình linh hoạt qua `.env`
   - Headers customizable
   - Timeout và retry settings

### ✅ CLI Tools

1. **main.py** - CLI chính với các tùy chọn:
   ```bash
   --full              # Crawl toàn bộ website
   --url <url>         # Crawl URL cụ thể
   --brand <brand>     # Crawl theo hãng
   --year <year>       # Crawl theo năm
   --model <code>      # Crawl model cụ thể
   --export            # Export sang JSON
   --verbose           # Verbose logging
   ```

2. **quick_start.py** - Script chạy nhanh cho URL mẫu

3. **view_data.py** - Tool xem dữ liệu:
   ```bash
   python view_data.py summary       # Tóm tắt
   python view_data.py models        # Danh sách models
   python view_data.py engines       # Danh sách engines
   python view_data.py documents     # Danh sách documents
   ```

4. **run_example.sh** - Interactive shell script

## 📁 Cấu trúc Files

```
crawler-kiagds/
├── __init__.py              # Package init
├── config.py                # Cấu hình
├── crawler.py               # Crawler chính
├── data_storage.py          # Quản lý database
├── utils.py                 # Utilities
├── main.py                  # CLI entry point
├── quick_start.py           # Quick start script
├── view_data.py             # Data viewer
├── run_example.sh           # Shell script
├── requirements.txt         # Dependencies
├── README.md                # Tài liệu chính
├── SETUP.md                 # Hướng dẫn setup
├── PROJECT_SUMMARY.md       # File này
└── data/                    # Output directory
    ├── kiagds_data.db      # SQLite database
    └── json/               # JSON exports
```

## 🔧 Cách sử dụng nhanh

### 1. Cài đặt

```bash
cd /Users/xuananh/Documents/work/github_repo/crawler-kiagds
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Crawl URL ban đầu

```bash
# Cách 1: Quick start
python quick_start.py

# Cách 2: CLI
python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128&docId=563305&page=4"
```

### 3. Xem dữ liệu

```bash
python view_data.py summary
python main.py --export
```

## 🔍 Phân tích trang web

### Cấu trúc URL đã phân tích

```
https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128&docId=563305&page=4
                   ↓        ↓       ↓        ↓          ↓           ↓           ↓
                   Mode    Brand   Year    Model     Engine       Doc        Page
```

**Các tham số:**
- `mode`: ETM (Electronic Technical Manual)
- `marke`: HY (Hyundai) hoặc KIA
- `year`: Năm sản xuất (1995-2026)
- `model`: Mã model
- `mkb`: Mã engine
- `docId`: ID tài liệu
- `page`: Số trang

### Hierarchy Crawling

```
Website
├── Brands (HY, KIA)
│   └── Years (1995-2026)
│       └── Models (lấy từ dropdown)
│           └── Engines (lấy từ dropdown)
│               └── Documents (lấy từ navigation tree)
│                   └── Pages (auto detect)
```

## 📊 Data Schema

### Database Tables

**models**
- id (PK)
- brand (TEXT)
- year (INTEGER)
- model_code (TEXT)
- model_name (TEXT)
- created_at (TIMESTAMP)

**engines**
- id (PK)
- model_id (FK)
- engine_code (TEXT)
- engine_name (TEXT)
- created_at (TIMESTAMP)

**documents**
- id (PK)
- engine_id (FK)
- doc_id (TEXT)
- doc_type (TEXT)
- doc_name (TEXT)
- page_number (INTEGER)
- content (TEXT) - HTML content
- url (TEXT)
- created_at (TIMESTAMP)

**crawl_log**
- id (PK)
- url (TEXT)
- status (TEXT)
- error_message (TEXT)
- crawled_at (TIMESTAMP)

## 🚀 Features nâng cao

1. **Auto Pagination**: Tự động phát hiện số trang từ pagination links
2. **Retry Logic**: Tự động retry khi request fail (3 lần)
3. **Rate Limiting**: Delay giữa các request (configurable)
4. **Error Recovery**: Tiếp tục crawl nếu một trang fail
5. **Progress Tracking**: Progress bar với tqdm
6. **Comprehensive Logging**: Log file + console output
7. **Data Extraction**:
   - HTML content
   - Text content
   - Images
   - Tables
   - Links

## 📦 Dependencies

```
requests==2.31.0          # HTTP requests
beautifulsoup4==4.12.2    # HTML parsing
lxml==4.9.3               # XML/HTML parser
selenium==4.15.2          # Browser automation (nếu cần)
webdriver-manager==4.0.1  # WebDriver management
pandas==2.1.3             # Data processing
python-dotenv==1.0.0      # Environment variables
tqdm==4.66.1              # Progress bars
fake-useragent==1.4.0     # User agent rotation
tabulate==0.9.0           # Table formatting
```

## ⚙️ Configuration

Tạo file `.env`:

```env
BASE_URL=https://kiagds.ru
DELAY_BETWEEN_REQUESTS=1
MAX_RETRIES=3
TIMEOUT=30
OUTPUT_DIR=./data
SAVE_FORMAT=json
```

## 🎓 Ví dụ sử dụng

### Ví dụ 1: Crawl URL cụ thể

```bash
python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128"
```

### Ví dụ 2: Crawl tất cả Hyundai 2023

```bash
python main.py --brand HY --year 2023
```

### Ví dụ 3: Crawl model cụ thể

```bash
python main.py --brand KIA --year 2022 --model 1234
```

### Ví dụ 4: Export dữ liệu

```bash
python main.py --export
# Output: data/json/*.json
```

### Ví dụ 5: Xem dữ liệu với Python

```python
import sqlite3

conn = sqlite3.connect('data/kiagds_data.db')
cursor = conn.cursor()

# Lấy tất cả models
cursor.execute('SELECT * FROM models')
models = cursor.fetchall()

# Lấy documents cho một engine
cursor.execute('''
    SELECT d.doc_name, d.page_number, d.url
    FROM documents d
    WHERE d.engine_id = ?
    ORDER BY d.doc_name, d.page_number
''', (1,))

conn.close()
```

## 🔒 Best Practices

1. **Respect robots.txt**: Kiểm tra robots.txt trước khi crawl
2. **Rate limiting**: Không crawl quá nhanh (default: 1s delay)
3. **Error handling**: Luôn handle exceptions
4. **Data validation**: Validate dữ liệu trước khi lưu
5. **Backup**: Export sang JSON thường xuyên

## ⚠️ Lưu ý

1. Website có thể thay đổi cấu trúc → cần update crawler
2. Có thể có captcha/anti-bot → cần thêm Selenium
3. Dữ liệu lớn → cần nhiều thời gian và dung lượng
4. Chỉ dùng cho mục đích học tập/nghiên cứu

## 🐛 Troubleshooting

### Lỗi kết nối

```bash
ping kiagds.ru
# Nếu không ping được → check internet/VPN
```

### Lỗi parsing

```bash
python main.py --url "..." --verbose
# Xem chi tiết trong crawler.log
```

### Database locked

```bash
rm data/kiagds_data.db
# Xóa database và crawl lại
```

## 📈 Kế hoạch mở rộng

1. **Selenium integration**: Xử lý JavaScript/AJAX
2. **Multi-threading**: Crawl song song
3. **Image download**: Tải và lưu images
4. **PDF export**: Export tài liệu sang PDF
5. **Web UI**: Dashboard để xem dữ liệu
6. **API**: REST API để truy vấn dữ liệu
7. **Docker**: Containerize application
8. **Cloud storage**: Lưu trữ trên S3/Cloud Storage

## 📝 License

MIT License - Free to use for personal and commercial purposes.

## 👨‍💻 Author

Created for crawling KiaGDS technical documentation.

---

**Status**: ✅ Hoàn thành
**Version**: 1.0.0
**Last Updated**: 2024



