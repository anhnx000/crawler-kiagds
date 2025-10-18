# 🎯 BẮT ĐẦU TẠI ĐÂY - START HERE

## Chào mừng đến với KiaGDS Crawler! 👋

Project này đã được tạo hoàn chỉnh để crawl toàn bộ tài liệu kỹ thuật từ trang web **kiagds.ru** cho các dòng xe KIA và HYUNDAI.

---

## ⚡ Quick Start (5 phút)

### Bước 1: Cài đặt

```bash
cd /Users/xuananh/Documents/work/github_repo/crawler-kiagds
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Bước 2: Test

```bash
python test_crawler.py
```

### Bước 3: Crawl!

```bash
# Crawl URL ban đầu (Hyundai ELANTRA N 2023)
python quick_start.py
```

### Bước 4: Xem kết quả

```bash
python view_data.py summary
```

**✅ Xong! Bạn đã crawl thành công!**

---

## 📚 Tài liệu

### Đọc theo thứ tự:

1. **[INDEX.md](INDEX.md)** 📑 - Danh mục tất cả files
2. **[QUICK_START.md](QUICK_START.md)** 🚀 - Hướng dẫn nhanh
3. **[README.md](README.md)** 📖 - Tài liệu chi tiết
4. **[SETUP.md](SETUP.md)** ⚙️ - Hướng dẫn setup
5. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** 📊 - Tổng quan kỹ thuật

---

## 🛠️ Các file quan trọng

### Scripts chạy được:

```bash
python main.py          # CLI chính
python quick_start.py   # Quick start
python test_crawler.py  # Test
python view_data.py     # Xem dữ liệu
./run_example.sh        # Interactive menu
```

### Modules chính:

- `crawler.py` - Crawler engine
- `data_storage.py` - Database & storage
- `utils.py` - Utilities
- `config.py` - Configuration

---

## 💡 Use Cases Phổ Biến

### 1. Crawl URL cụ thể

```bash
python main.py --url "https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128"
```

### 2. Crawl theo hãng/năm

```bash
python main.py --brand HY --year 2023
```

### 3. Xem dữ liệu

```bash
python view_data.py summary
python main.py --export
```

---

## 📊 Dữ liệu đầu ra

### SQLite Database

**File**: `data/kiagds_data.db`

**Tables**:
- `models` - Thông tin xe
- `engines` - Thông tin động cơ
- `documents` - Tài liệu (HTML content)
- `crawl_log` - Logs

### JSON Export

**Location**: `data/json/`

**Files**:
- `models.json`
- `engines.json`
- `documents.json`
- `crawl_log.json`

---

## 🔧 Cấu hình

### Tùy chọn (nếu cần)

```bash
cp .env.example .env
# Edit .env file
```

**Settings quan trọng**:
- `DELAY_BETWEEN_REQUESTS=1` - Delay giữa requests (seconds)
- `MAX_RETRIES=3` - Số lần retry
- `TIMEOUT=30` - Request timeout (seconds)

---

## 🎯 Cách hoạt động

### URL Structure

```
https://kiagds.ru/?mode=ETM&marke=HY&year=2023&model=9602&mkb=128
                   Mode    Brand   Year    Model     Engine
```

### Crawl Hierarchy

```
1. Brands (HY, KIA)
   └─> 2. Years (1995-2026)
       └─> 3. Models (từ dropdown)
           └─> 4. Engines (từ dropdown)
               └─> 5. Documents (từ navigation tree)
                   └─> 6. Pages (auto detect)
```

### Data Flow

```
kiagds.ru → Crawler → Parser → Database → JSON Export
```

---

## ✅ Checklist

- [ ] Cài đặt: `pip install -r requirements.txt`
- [ ] Test: `python test_crawler.py`
- [ ] Crawl đầu tiên: `python quick_start.py`
- [ ] Xem dữ liệu: `python view_data.py summary`
- [ ] Export JSON: `python main.py --export`
- [ ] Đọc tài liệu: [README.md](README.md)

---

## 🆘 Help

### Lỗi thường gặp

**Connection failed**
```bash
ping kiagds.ru
# Kiểm tra internet/VPN
```

**No module named 'xxx'**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Database locked**
```bash
rm data/kiagds_data.db
# Crawl lại
```

### Xem logs

```bash
tail -f crawler.log
```

### Tài liệu

- [INDEX.md](INDEX.md) - File index
- [QUICK_START.md](QUICK_START.md) - Quick guide
- [README.md](README.md) - Full docs

---

## 🌟 Features

- ✅ Auto crawl toàn bộ website
- ✅ Tự động phát hiện và duyệt tất cả nhánh
- ✅ Xử lý phân trang tự động
- ✅ SQLite + JSON storage
- ✅ Retry logic & error handling
- ✅ Progress bars
- ✅ Comprehensive logging
- ✅ CLI tool đầy đủ

---

## 📈 Next Steps

1. **Setup** - Cài đặt dependencies ✓
2. **Test** - Chạy test suite ✓
3. **Crawl** - Crawl dữ liệu đầu tiên ✓
4. **Explore** - Xem và phân tích dữ liệu
5. **Custom** - Customize crawler theo nhu cầu
6. **Scale** - Crawl toàn bộ website (optional)

---

## 📞 Support

**Files hữu ích**:
- [INDEX.md](INDEX.md) - Danh mục files
- [QUICK_START.md](QUICK_START.md) - Quick start
- [README.md](README.md) - Tài liệu đầy đủ
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Kiến trúc

**Logs**:
- `crawler.log` - Crawler logs
- `data/kiagds_data.db` - Database (bảng crawl_log)

---

## 🚀 TL;DR

```bash
# Setup
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt

# Test
python test_crawler.py

# Crawl
python quick_start.py

# View
python view_data.py summary
```

**Done! 🎉**

---

**Để bắt đầu chi tiết hơn, đọc [QUICK_START.md](QUICK_START.md)**

**Để hiểu toàn bộ project, đọc [README.md](README.md)**

**Happy Crawling! 🕷️**



