# Web Scraping & Data Collection

Two scrapers that collect raw datasets from the web for later analysis and model training.

| Folder | Tool | What it collects | Output |
|---|---|---|---|
| [`scrapy_books/`](scrapy_books/) | **Scrapy** spider | Crawls every page of books.toscrape.com, follows pagination, opens each book's detail page and extracts title, description, price, stock and page number | `books_dataset.csv`: 1,000 books |
| [`selenium_waste_images/`](selenium_waste_images/) | **Selenium** + requests | Opens an image search for waste categories, scrolls until no new results load (infinite scroll), collects image URLs and downloads the images | Image-URL datasets for 4 classes (bottle, cardboard, glass, tin can): ~1,380 rows. Used to build an image dataset for a waste-classification CNN |

## Run

```bash
pip install scrapy selenium requests
cd scrapy_books && scrapy crawl pola -o books_dataset.csv
python selenium_waste_images/scrape_waste_images.py   # needs Chrome + chromedriver
```

## Tech stack

Python · Scrapy (spiders, CSS selectors, request callbacks) · Selenium WebDriver · requests · CSV

---
Data Analysis & Mining coursework, Helwan National University. Author: **Pola Atif**.
