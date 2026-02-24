import scrapy
from typing import Dict

class HmSpider(scrapy.Spider):
    name = "hm_us"
    allowed_domains = ["hm.com"]
    start_urls = [
        # Example: 'https://www2.hm.com/en_us/men/products/view-all.html'
    ]

    def parse(self, response):
        # Implement product extraction logic
        for product in response.css(".product-item"):
            yield {
                "title": product.css(".item-heading::text").get(),
                "brand": "H&M",
                "store": "H&M US",
                "price": product.css(".price regular::text").get(),
                "currency": "USD",
                "color": product.css(".color::text").get(),
                "description": product.css(".item-description::text").get(),
                "image_url": product.css("img::attr(src)").get(),
                "product_url": response.urljoin(product.css("a::attr(href)").get()),
                "availability": True,
            }
