import requests
from bs4 import BeautifulSoup
import pandas as pd

print("Starting to extract quotes and authors data...")

url = "http://quotes.toscrape.com/"
response = requests.get(url)

# 2. Parsing the HTML
soup = BeautifulSoup(response.text, 'html.parser')

quotes_data = []

# 3. Finding each quote block (According to your copied code)
quotes_blocks = soup.find_all('div', class_='quote')

for block in quotes_blocks:
    # Finding the quote text (span tag, class 'text')
    quote_text = block.find('span', class_='text').text
    
    # Finding the author's name (small tag, class 'author')
    author_name = block.find('small', class_='author').text
    
    # Saving the data
    quotes_data.append({
        'Quote': quote_text,
        'Author': author_name
    })

# 4. Converting the data into a CSV file
df = pd.DataFrame(quotes_data)
df.to_csv('client_quotes_data.csv', index=False)

print("Task Complete! 'client_quotes_data.csv' has been created in your folder.")