import scrapy
from typing import Dict

class NordstromSpider(scrapy.Spider):
    name = "nordstrom_us"
    allowed_domains = ["nordstrom.com"]
    start_urls = [
        # Example: 'https://shop.nordstrom.com/c/mens-clothing'
    ]

    def parse(self, response):
        # Implement product extraction logic
        for product in response.css(".product-card"):
            yield {
                "title": product.css(".product-title::text").get(),
                "brand": product.css(".brand-name::text").get(),
                "store": "Nordstrom US",
                "price": product.css(".price-amount::text").get(),
                "currency": "USD",
                "color": product.css(".color-swatch::attr(title)").get(),
                "description": product.css(".product-description::text").get(),
                "image_url": product.css("img::attr(src)").get(),
                "product_url": response.urljoin(product.css("a::attr(href)").get()),
                "availability": True,
            }
