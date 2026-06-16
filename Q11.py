import requests
from bs4 import BeautifulSoup
import json

url = "http://quotes.toscrape.com"
all_quotes = []

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    quote_divs = soup.find_all('div', class_='quote')
    for div in quote_divs:
        text = div.find('span', class_='text').text
        author = div.find('small', class_='author').text
        all_quotes.append({
            "quote": text,
            "author": author
        })
    next_li = soup.find('li', class_='next')
    if next_li:
        url = "http://quotes.toscrape.com" + next_li.find('a')['href']
    else:
        url = None
print("Quotes by Albert Einstein:")
for q in all_quotes:
    if q['author'] == 'Albert Einstein':
        print(f"- {q['quote']}")

print("-" * 50)

with open('quotes.json', 'w', encoding='utf-8') as file:
    json.dump(all_quotes, file, indent=4)
print("Total number of quotes scraped:", len(all_quotes))
