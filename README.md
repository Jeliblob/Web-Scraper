#Web Scraper
============

A Python project that scrapes product names and prices from a website, stores them in a SQLite database with timestamps, and analyses the data using pandas and matplotlib.

It is currently set up for Books to Scrape, a site built for practising web scraping.

What it does:
-------------
Scrapes product names and prices from a page using requests and BeautifulSoup for a given number of pages.
Stores each item in a local SQLite database, along with the source URL and a timestamp of when it was scraped.
Analyses the stored data with pandas and plots it with matplotlib.