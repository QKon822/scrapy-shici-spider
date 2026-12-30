# -*- coding: utf-8 -*-
import re

import scrapy
from shici.items import ShiciItem


class TangshiSpider(scrapy.Spider):
    name = "tangshi"
    allowed_domains = ["www.bspider.top"]
    start_urls = ["http://www.bspider.top/gushiwen/ts/"]

    def parse(self, response):
        # 列表页：//div[@class='typecont']/span 中每个 span 对应一首诗
        for row in response.xpath("//div[@class='typecont']/span"):
            item = ShiciItem()
            # 详情页链接：a/@href
            url = row.xpath("a/@href").get()
            # 诗名：a/text()
            item["name"] = row.xpath("a/text()").get()
            # 作者：span 下的文本，形如 "(元稹)"，去掉括号
            author = row.xpath("text()").get()
            if author is not None:
                author = author.replace("(", "").replace(")", "")
            item["author"] = author
            # 携带 item 进入详情页解析，回调 parse_detail
            yield scrapy.Request(
                response.urljoin(url), meta={"item": item}, callback=self.parse_detail
            )

    def parse_detail(self, response):
        item = response.meta["item"]
        # 详情页正文：//div[@class='contson'] 的字符串值
        content = response.xpath("string(//div[@class='contson'])").get()
        if content is not None:
            # 去掉换行符和空白字符
            content = re.sub(r"\s+", "", content)
        item["content"] = content
        yield item
