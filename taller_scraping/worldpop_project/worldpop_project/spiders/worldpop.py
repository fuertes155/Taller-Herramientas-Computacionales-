import scrapy


class WorldPopSpider(scrapy.Spider):
    name = "worldpop"
    allowed_domains = ["worldometers.info"]
    start_urls = ["https://www.worldometers.info/world-population/"]

    def parse(self, response):
        # Seleccionamos la tabla de "World Population by Year"
        table = response.xpath('//table[contains(@class,"table")]')[0]

        for row in table.xpath(".//tbody/tr"):
            yield {
                "Year": row.xpath(".//td[1]/text()").get(default="").strip(),
                "World Population": row.xpath(".//td[2]/text()").get(default="").strip(),
                "Yearly Change": row.xpath(".//td[3]/text()").get(default="").strip(),
                "Net Change": row.xpath(".//td[4]/text()").get(default="").strip(),
                "Density (P/Km²)": row.xpath(".//td[5]/text()").get(default="").strip(),
                "Urban Pop %": row.xpath(".//td[6]/text()").get(default="").strip(),
                "Urban Population": row.xpath(".//td[7]/text()").get(default="").strip(),
            }
