# 📰 News Scraper

This project is a simple Python-based web scraper that fetches the latest news headlines from the [BBC News](https://www.bbc.com/news) website and stores them in a text file.

## 📌 Features

- Scrapes news headlines from the BBC News homepage.
- Cleans and removes duplicate or empty headlines.
- Saves headlines to a local text file `top_headlines.txt`.

## 🛠️ Tech Stack

- Python
- **Libraries Used :**
  - requests
  - BeautifulSoup (from `bs4`)

## 📂 File Structure

├── news_scraper.py # Main script to scrape and save headlines

├── top_headlines.txt # Output file containing extracted headlines

└── README.md # Project documentation

##  Install Dependencies

    pip install requests beautifulsoup4

 ## Run the Scraper

    python news_scraper.py

## View the Output

Open the top_headlines.txt file to see the scraped headlines.