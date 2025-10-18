# Hướng dẫn cài đặt nhanh

## Bước 1: Cài đặt dependencies

```bash
# Tạo virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# hoặc venv\Scripts\activate  # Windows

# Cài đặt packages
pip install -r requirements.txt
```

## Bước 2: Chạy crawler cho URL cụ thể

```bash
# Crawl URL từ yêu cầu ban đầu
python quick_start.py
```

Hoặc:

```bash
python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128&docId=563305&page=4"
```

## Bước 3: Xem dữ liệu đã crawl

```bash
# Xem tóm tắt
python view_data.py summary

# Xem danh sách models
python view_data.py models

# Xem danh sách engines
python view_data.py engines

# Xem documents
python view_data.py documents
```

## Bước 4: Export dữ liệu sang JSON

```bash
python main.py --export
```

Dữ liệu sẽ được lưu trong thư mục `data/json/`

## Các tùy chọn crawl khác

### Crawl theo hãng và năm

```bash
# Hyundai 2023
python main.py --brand HY --year 2023

# KIA 2022
python main.py --brand KIA --year 2022
```

### Crawl toàn bộ website (không khuyến nghị)

```bash
python main.py --full
```

⚠️ **Cảnh báo**: Crawl toàn bộ sẽ mất rất nhiều thời gian!

## Cấu trúc dữ liệu output

### SQLite Database

- **File**: `data/kiagds_data.db`
- **Tables**: models, engines, documents, crawl_log

### JSON Files (sau khi export)

- `data/json/models.json` - Danh sách models
- `data/json/engines.json` - Danh sách engines
- `data/json/documents.json` - Tài liệu chi tiết
- `data/json/crawl_log.json` - Log quá trình crawl

## Troubleshooting

### Lỗi "No module named 'bs4'"

```bash
pip install beautifulsoup4
```

### Lỗi "Database is locked"

```bash
# Đóng tất cả script đang chạy
# Hoặc xóa file database và chạy lại
rm data/kiagds_data.db
```

### Lỗi kết nối

Kiểm tra:

1. Kết nối internet
2. Website có hoạt động không: <https://kiagds.ru>
3. Tăng delay trong `.env`: `DELAY_BETWEEN_REQUESTS=3`

## Tips

1. **Bắt đầu nhỏ**: Crawl URL cụ thể trước khi crawl toàn bộ
2. **Kiểm tra dữ liệu**: Dùng `view_data.py` để xem dữ liệu đã crawl
3. **Backup**: Export sang JSON thường xuyên
4. **Log**: Kiểm tra file `crawler.log` nếu có lỗi



