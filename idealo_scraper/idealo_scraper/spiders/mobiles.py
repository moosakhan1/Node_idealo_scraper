import scrapy
from scrapy_playwright.page import PageMethod
from idealo_scraper.items import MobileItem

class MobilesSpider(scrapy.Spider):
    name = 'mobiles'
    allowed_domains = ['idealo.fr']

    async def start(self):
        # First page: /cat/19116/smartphones.html
        # Subsequent pages: /cat/19116I16-15/smartphones.html, /cat/19116I16-30/smartphones.html, etc.
        # Last page: /cat/19116I16-1665/smartphones.html (total ~112 pages)

        urls = []

        # First page (no pagination parameter)
        urls.append("https://www.idealo.fr/cat/19116/smartphones.html")

        # Generate subsequent pages (increment by 15 each time)
        for page in range(1, 50):  # Increased pages for more comprehensive scraping
            offset = page * 15
            url = f"https://www.idealo.fr/cat/19116I16-{offset}/smartphones.html"
            urls.append(url)

        for url in urls:
            self.logger.info(f'Generated URL: {url}')
            yield scrapy.Request(
                url=url,
                callback=self.parse,
                meta={
                    "playwright": True,
                    "playwright_include_page": True,
                    "playwright_context_kwargs": {
                        "viewport": {"width": 1920, "height": 1080},
                        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                    },
                    "playwright_page_goto_kwargs": {
                        "timeout": 20000,  # Increased slightly to 20 seconds to avoid timeout errors
                        "wait_until": "domcontentloaded"  # Changed from networkidle to domcontentloaded for faster loading
                    },
                    "playwright_page_methods": [
                        PageMethod("wait_for_timeout", 1000),  # Just 1 second wait
                        PageMethod("wait_for_load_state", "domcontentloaded"),  # Ensure DOM is loaded
                    ],
                }
            )

    async def parse(self, response):
        page = response.meta["playwright_page"]

        try:
            self.logger.info(f'Processing page: {response.url}')
            
            try:
                await page.wait_for_selector('.sr-resultList_NAJkZ', timeout=10000)
                self.logger.info('Found main result container')
            except Exception as e:
                self.logger.warning(f'Main container not found, trying alternatives: {e}')
                try:
                    await page.wait_for_selector('[class*="resultList"], [class*="product"]', timeout=5000)
                    self.logger.info('Found alternative container')
                except Exception as e2:
                    self.logger.error(f'No containers found: {e2}')
                    return


            products_data = await page.evaluate("""
                () => {
                    console.log('Starting product extraction...');
                    const products = [];

                    // Use the exact product card selector from the provided HTML
                    let productElements = document.querySelectorAll('.sr-resultItemTile_B0odU');
                    console.log('Found with main selector:', productElements.length);
                    
                    // Fallback to more generic selectors if needed
                    if (productElements.length === 0) {
                        productElements = document.querySelectorAll('[class*="sr-resultItemTile"]');
                        console.log('Found with fallback 1:', productElements.length);
                    }
                    if (productElements.length === 0) {
                        productElements = document.querySelectorAll('[class*="resultItemTile"]');
                        console.log('Found with fallback 2:', productElements.length);
                    }
                    if (productElements.length === 0) {
                        productElements = document.querySelectorAll('.productTile, .product-tile, [class*="product"]');
                        console.log('Found with generic fallback:', productElements.length);
                    }

                    console.log('Total product elements found:', productElements.length);

                    productElements.forEach((product, index) => {
                        try {
                            // Use exact selectors from the provided HTML structure
                            const titleElement = product.querySelector('.sr-productSummary__title_f5flP') || 
                                                product.querySelector('[class*="title"]') ||
                                                product.querySelector('h3, h2, [class*="name"]');
                            
                            const priceElement = product.querySelector('.sr-detailedPriceInfo__price_sYVmx') ||
                                               product.querySelector('[class*="price"]');
                            
                            const ratingElement = product.querySelector('.sr-starRating__count_laI5k') ||
                                                product.querySelector('[class*="rating"]') ||
                                                product.querySelector('[class*="star"]');

                            if (titleElement && priceElement) {
                                const title = titleElement.textContent?.trim() || '';
                                const price = priceElement.textContent?.trim() || '';
                                const rating = ratingElement?.textContent?.trim() || 'No rating';

                                if (title && price) {
                                    products.push({
                                        title: title,
                                        price: price,
                                        rating: rating
                                    });
                                }
                            }
                        } catch (error) {
                            console.log(`Error processing product ${index}:`, error);
                        }
                    });

                    console.log('Total products extracted:', products.length);
                    return products;
                }
            """)

            for product_data in products_data:
                item = MobileItem()
                item['title'] = product_data['title']
                item['price'] = product_data['price']
                item['rating'] = product_data['rating']
                yield item

            self.logger.info(f'Successfully extracted {len(products_data)} products from {response.url}')

        except Exception as e:
            self.logger.error(f'Error parsing page {response.url}: {str(e)}')

        finally:
            await page.close()
