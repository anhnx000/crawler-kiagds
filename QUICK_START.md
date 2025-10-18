# 🚀 Quick Start Guide

## Bắt đầu trong 5 phút

### Bước 1: Cài đặt (2 phút)

```bash
# Di chuyển đến thư mục project
cd /Users/xuananh/Documents/work/github_repo/crawler-kiagds

# Tạo virtual environment
python3 -m venv venv

# Kích hoạt virtual environment
source venv/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt
```

### Bước 2: Test (1 phút)

```bash
# Chạy test để đảm bảo mọi thứ hoạt động
python test_crawler.py
```

Nếu tất cả tests đều PASS ✅, bạn có thể tiếp tục!

### Bước 3: Crawl đầu tiên (2 phút)

```bash
# Option 1: Quick start với URL mẫu
python quick_start.py

# Option 2: Crawl URL tùy chỉnh
python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128"
```

### Bước 4: Xem kết quả

```bash
# Xem tóm tắt dữ liệu đã crawl
python view_data.py summary

# Export sang JSON
python main.py --export

# Xem file JSON
cat data/json/models.json
```

## 📚 Các lệnh thường dùng

### Crawl theo URL

```bash
python main.py --url "URL_CUA_BAN"
```

### Crawl theo hãng và năm

```bash
# Hyundai 2023
python main.py --brand HY --year 2023

# KIA 2022
python main.py --brand KIA --year 2022
```

### Xem dữ liệu

```bash
# Tóm tắt
python view_data.py summary

# Models
python view_data.py models

# Engines
python view_data.py engines

# Documents
python view_data.py documents
```

### Export dữ liệu

```bash
python main.py --export
```

## 🎯 Use Cases

### Use Case 1: Crawl một model cụ thể

```bash
# Crawl Hyundai ELANTRA N 2023
python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128"
```

### Use Case 2: Crawl tất cả models của một năm

```bash
python main.py --brand HY --year 2023
```

### Use Case 3: Batch crawl nhiều năm

```bash
# Tạo script
for year in 2020 2021 2022 2023; do
    python main.py --brand HY --year $year
done
```

## 📊 Xem và phân tích dữ liệu

### Option 1: Command line

```bash
python view_data.py summary
```

### Option 2: Python script

```python
import sqlite3

conn = sqlite3.connect('data/kiagds_data.db')
cursor = conn.cursor()

# Đếm models
cursor.execute('SELECT COUNT(*) FROM models')
print(f"Total models: {cursor.fetchone()[0]}")

# Lấy danh sách models
cursor.execute('SELECT brand, year, model_name FROM models')
for row in cursor.fetchall():
    print(row)

conn.close()
```

### Option 3: Export JSON và dùng jq

```bash
# Export
python main.py --export

# Filter với jq
cat data/json/models.json | jq '.[] | select(.year == 2023)'
```

## ⚙️ Cấu hình

### Tạo file .env (tùy chọn)

```bash
cp .env.example .env
```

Chỉnh sửa `.env`:

```env
DELAY_BETWEEN_REQUESTS=2  # Tăng delay nếu bị rate limit
MAX_RETRIES=5             # Tăng retry nếu connection không ổn định
TIMEOUT=60                # Tăng timeout cho trang load chậm
```

## 🐛 Troubleshooting

### Lỗi: Connection failed

```bash
# Kiểm tra internet
ping kiagds.ru

# Kiểm tra website có hoạt động không
curl -I https://kiagds.ru
```

### Lỗi: No module named 'xxx'

```bash
# Activate virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Lỗi: Database locked

```bash
# Đóng tất cả script đang chạy
# Xóa database và crawl lại
rm data/kiagds_data.db
python main.py --url "YOUR_URL"
```

## 💡 Tips & Tricks

### Tip 1: Crawl hiệu quả

- Bắt đầu với URL cụ thể trước
- Test với một model trước khi crawl toàn bộ
- Sử dụng `--verbose` để debug

### Tip 2: Quản lý dữ liệu

- Export sang JSON thường xuyên để backup
- Dùng `view_data.py` để kiểm tra progress
- Check log file `crawler.log` nếu có lỗi

### Tip 3: Performance

- Tăng `DELAY_BETWEEN_REQUESTS` nếu bị block
- Giảm delay nếu muốn crawl nhanh hơn (cẩn thận với rate limit)
- Sử dụng multi-threading cho crawl song song (coming soon)

## 📈 Next Steps

1. ✅ Setup và test crawler
2. ✅ Crawl dữ liệu đầu tiên
3. ✅ Xem và phân tích dữ liệu
4. 📖 Đọc [README.md](README.md) để hiểu chi tiết
5. 📖 Đọc [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) để biết cấu trúc
6. 🔧 Custom crawler theo nhu cầu

## 🆘 Cần trợ giúp?

1. Xem [README.md](README.md) - Tài liệu chi tiết
2. Xem [SETUP.md](SETUP.md) - Hướng dẫn setup
3. Xem [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Tổng quan project
4. Check `crawler.log` - Log file
5. Run `python test_crawler.py` - Test suite

---

**Happy Crawling! 🕷️**



