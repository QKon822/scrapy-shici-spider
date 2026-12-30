# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class ShiciItem(scrapy.Item):
    """唐诗：诗名、作者、正文"""
    name = scrapy.Field()     # 诗名
    author = scrapy.Field()   # 作者
    content = scrapy.Field()  # 诗词正文
