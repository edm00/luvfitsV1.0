import scrapy
from itemadapter import ItemAdapter

class FashionScraperPipeline:
    def process_item(self, item, spider):
        # Normalize and clean item fields here
        adapter = ItemAdapter(item)
        # Example: convert price to float
        price = adapter.get('price')
        if price:
            try:
                adapter['price'] = float(str(price).replace('$', '').replace(',', '').strip())
            except Exception:
                adapter['price'] = None
        return item
