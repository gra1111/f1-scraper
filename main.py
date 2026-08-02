from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings


if __name__ == "__main__":
    # ejecutar el spider
    process = CrawlerProcess(get_project_settings())
    process.crawl("formula1_spider")
    process.start()
