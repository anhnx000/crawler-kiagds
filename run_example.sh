#!/bin/bash

# Script ví dụ để chạy crawler

echo "=== KiaGDS Crawler - Examples ==="
echo ""

# Kiểm tra virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "Choose an option:"
echo "1. Crawl specific URL (Recommended)"
echo "2. Crawl Hyundai 2023"
echo "3. Crawl KIA 2023"
echo "4. Export data to JSON"
echo "5. Full website crawl (WARNING: Takes very long!)"
echo ""
read -p "Enter option (1-5): " option

case $option in
    1)
        read -p "Enter URL: " url
        python main.py --url "$url"
        ;;
    2)
        python main.py --brand HY --year 2023
        ;;
    3)
        python main.py --brand KIA --year 2023
        ;;
    4)
        python main.py --export
        ;;
    5)
        read -p "Are you sure? This will take a very long time (y/N): " confirm
        if [ "$confirm" = "y" ] || [ "$confirm" = "Y" ]; then
            python main.py --full
        else
            echo "Cancelled."
        fi
        ;;
    *)
        echo "Invalid option"
        ;;
esac

echo ""
echo "Done!"


