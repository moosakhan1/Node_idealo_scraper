#!/usr/bin/env python
"""
Simple script to run the scraper
"""
import subprocess
import sys
import os

def run_scraper():
    try:
        print("🚀 Starting mobile scraper...")
        
        # Run the scrapy spider
        result = subprocess.run([
            sys.executable, "-m", "scrapy", "crawl", "mobiles"
        ], cwd=os.path.dirname(os.path.abspath(__file__)))
        
        if result.returncode == 0:
            print("✅ Scraping completed successfully!")
            print("📄 Check scrapedProducts.json for results")
        else:
            print("❌ Scraping failed!")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    run_scraper()
