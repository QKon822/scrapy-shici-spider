# Scrapy settings for shici project

BOT_NAME = "shici"

SPIDER_MODULES = ["shici.spiders"]
NEWSPIDER_MODULE = "shici.spiders"

# 实验使用教学镜像站，不检查 robots.txt
ROBOTSTXT_OBEY = False

# 浏览器 User-Agent
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

# 并发请求数与下载延迟
CONCURRENT_REQUESTS = 8
CONCURRENT_REQUESTS_PER_DOMAIN = 8
DOWNLOAD_DELAY = 0.1
# 单页超时与重试次数
DOWNLOAD_TIMEOUT = 15
RETRY_TIMES = 1

# 导出字段顺序与编码
FEED_EXPORT_FIELDS = ["name", "author", "content"]
FEED_EXPORT_ENCODING = "utf-8-sig"

LOG_LEVEL = "INFO"
