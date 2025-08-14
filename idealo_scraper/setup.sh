#!/bin/bash

echo "🚀 Setting up Scrapy Mobile Scraper..."

# Create virtual environment
python -m venv scrapy_env

# Activate virtual environment (Linux/Mac)
source scrapy_env/bin/activate

# For Windows, use: scrapy_env\Scripts\activate

# Install requirements
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium

echo "✅ Setup complete!"
echo ""
echo "To run the scraper:"
echo "1. Activate virtual environment: source scrapy_env/bin/activate"
echo "2. Run spider: scrapy crawl mobiles"
echo ""
echo "Output will be saved to scrapedProducts.json"
