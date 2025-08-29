# Scrapy settings for worldpop_project project

BOT_NAME = "worldpop_project"

SPIDER_MODULES = ["worldpop_project.spiders"]
NEWSPIDER_MODULE = "worldpop_project.spiders"

# Addons (puedes dejarlo vacío si no usas nada extra)
ADDONS: dict = {}

# 🚨 Importante: No obedecer robots.txt (sino te bloquea con 403)
ROBOTSTXT_OBEY = False

# User-Agent y Headers personalizados para evitar bloqueos
DEFAULT_REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/115.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en",
}

# Configuración de concurrencia y delays para no sobrecargar el sitio
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Codificación de salida
FEED_EXPORT_ENCODING = "utf-8"

# ⚡ Middleware para usar Selenium en las requests
DOWNLOADER_MIDDLEWARES = {
    "worldpop_project.selenium_download.SeleniumDownloaderMiddleware": 543,
}
