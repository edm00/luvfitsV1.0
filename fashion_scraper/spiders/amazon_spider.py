import scrapy
from typing import Dict

class AmazonSpider(scrapy.Spider):
    name = "amazon_us"
    allowed_domains = ["amazon.com"]
    start_urls = [
        # Example: 'https://www.amazon.com/s?k=mens+clothing'
    ]

    def parse(self, response):
        # Implement product extraction logic
        for product in response.css(".s-result-item"):
            yield {
                "title": product.css(".a-text-normal::text").get(),
                "brand": product.css(".a-size-base-plus::text").get(),
                "store": "Amazon US",
                "price": product.css(".a-price-whole::text").get(),
                "currency": "USD",
                "color": product.css(".a-color-base::text").get(),
                "description": product.css(".a-row.a-size-base.a-color-secondary::text").get(),
                "image_url": product.css("img::attr(src)").get(),
                "product_url": response.urljoin(product.css("a::attr(href)").get()),
                "availability": True,
            }
