
import scrapy

class BooksSpider(scrapy.Spider):
    name = "pola"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/catalogue/page-1.html"]

    def parse(self, response):

        page_number = response.url.split("-")[-1].split(".")[0]
        books = response.css("article.product_pod")

        for book in books:
            book_name = book.css("h3 a::attr(title)").get()
            book_price = book.css("p.price_color::text").get()
            stock = "".join(book.css("p.instock.availability::text").getall()).strip()

            book_link = response.urljoin(book.css("h3 a::attr(href)").get())

            yield response.follow(
                book_link,
                callback=self.parse_book,
                meta={
                    "name": book_name,
                    "price": book_price,
                    "stock": stock,
                    "page": page_number
                }
            )

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_book(self, response):
        description = response.css("#product_description ~ p::text").get()

        yield {
            "book_name": response.meta["name"],
            "book_description": description,
            "book_price": response.meta["price"],
            "stock": response.meta["stock"],
            "page": response.meta["page"]
        }
