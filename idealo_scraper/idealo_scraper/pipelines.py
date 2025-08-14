import csv
import os
from itemadapter import ItemAdapter

class CsvWriterPipeline:
    def __init__(self):
        self.file = None
        self.writer = None

    def open_spider(self, spider):
        # Create CSV file with spider name
        filename = f'{spider.name}_data.csv'
        self.file = open(filename, 'w', newline='', encoding='utf-8')
        
        # Create CSV writer with headers
        self.writer = csv.DictWriter(
            self.file, 
            fieldnames=['title', 'price', 'rating'],
            quoting=csv.QUOTE_ALL
        )
        self.writer.writeheader()
        spider.logger.info(f'CSV file created: {filename}')

    def close_spider(self, spider):
        if self.file:
            self.file.close()
            spider.logger.info('CSV file closed')

    def process_item(self, item, spider):
        adapter = ItemAdapter(item)
        
        # Write item to CSV
        self.writer.writerow({
            'title': adapter.get('title', ''),
            'price': adapter.get('price', ''),
            'rating': adapter.get('rating', '')
        })
        
        # Flush to ensure data is written immediately
        self.file.flush()
        
        return item
