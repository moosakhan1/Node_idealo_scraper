import json
import asyncio
from playwright.async_api import async_playwright

async def scrape_mobile_list():
    products = []

    # Generate URLs
    urls = ["https://www.idealo.fr/cat/19116/smartphones.html"]
    for offset in range(15, 1666, 15):  # 15 se start, 1665 tak
        urls.append(f"https://www.idealo.fr/cat/19116I16-{offset}/smartphones.html")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # Headless False so you can see
        page = await browser.new_page()

        for url in urls:
            print(f"📡 Scraping: {url}")
            try:
                await page.goto(url, wait_until="networkidle", timeout=120000)
                await page.wait_for_timeout(3000)  # extra wait for content load
                await page.wait_for_selector("div.resultList--GRID", timeout=30000)

                # Extract products
                page_products = await page.evaluate("""
                    () => {
                        const container = document.querySelector("div.resultList--GRID");
                        if (!container) return [];
                        return Array.from(container.children).map(card => {
                            const title = card.querySelector("[class^='sr-productSummary__title']")?.innerText.trim() || null;
                            const price = card.querySelector(".sr-detailedPriceInfo__price_sYVmx")?.innerText.trim() || null;
                            const img = card.querySelector("img")?.src || null;
                            const link = card.querySelector("a")?.href || null;
                            const rating = card.querySelector("[class^='sr-productRating__avg']")?.innerText.trim() || null;
                            return { title, price, img, link, rating };
                        });
                    }
                """)

                print(f"✅ Found {len(page_products)} products on this page")
                products.extend(page_products)

            except Exception as e:
                print(f"❌ Error scraping {url}: {e}")

        await browser.close()

    # Save to JSON
    with open("scrapedProducts.json", "w", encoding="utf-8") as f:
        json.dump(products, f, ensure_ascii=False, indent=2)

    print(f"\n🎯 Total {len(products)} products saved to scrapedProducts.json")

if __name__ == "__main__":
    asyncio.run(scrape_mobile_list())
