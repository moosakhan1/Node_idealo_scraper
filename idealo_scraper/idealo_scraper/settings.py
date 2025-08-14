BOT_NAME = 'idealo_scraper'

SPIDER_MODULES = ['idealo_scraper.spiders']
NEWSPIDER_MODULE = 'idealo_scraper.spiders'

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

DOWNLOAD_DELAY = 10  # Increased from 5 to 10 seconds
RANDOMIZE_DOWNLOAD_DELAY = True

# Configure concurrent requests (kept at 1 to avoid rate limiting)
CONCURRENT_REQUESTS = 1
CONCURRENT_REQUESTS_PER_DOMAIN = 1

# Enable Playwright
DOWNLOAD_HANDLERS = {
    "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}

TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"

PLAYWRIGHT_BROWSER_TYPE = "chromium"
PLAYWRIGHT_LAUNCH_OPTIONS = {
    "headless": False,
    "timeout": 300000,  # Increased to 5 minutes
    "slow_mo": 3000,    # Increased slow motion to 3 seconds
    "args": [
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-blink-features=AutomationControlled",
        "--disable-extensions",
    ]
}

ITEM_PIPELINES = {
    'idealo_scraper.pipelines.CsvWriterPipeline': 300,
}

USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

LOG_LEVEL = 'INFO'

RETRY_ENABLED = True
RETRY_TIMES = 5  # Increased retry attempts
RETRY_HTTP_CODES = [500, 502, 503, 504, 408, 429]

AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 8    # Increased from 3
AUTOTHROTTLE_MAX_DELAY = 30     # Increased from 10
AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0

DOWNLOAD_TIMEOUT = 300  # 5 minutes timeout for downloads
