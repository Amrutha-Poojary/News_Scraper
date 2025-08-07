import requests
from bs4 import BeautifulSoup

# URL of the news site
url = "https://www.bbc.com/news"

# Send GET request
response = requests.get(url)

# Check response
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find all headline tags (usually h2 or h3, depends on the site)
    # For BBC, class is usually 'gs-c-promo-heading__title'
    headlines = soup.find_all('h2')

    # Extract and clean headlines
    cleaned_headlines = []
    for headline in headlines:
        text = headline.get_text().strip()
        if text and text not in cleaned_headlines:
            cleaned_headlines.append(text)

    # Save to file
    with open('top_headlines.txt', 'w', encoding='utf-8') as f:
        for i, title in enumerate(cleaned_headlines, 1):
            f.write(f"{i}. {title}\n")

    print(f"✅ {len(cleaned_headlines)} headlines saved to top_headlines.txt")

else:
    print("❌ Failed to fetch the page. Status Code:", response.status_code)
