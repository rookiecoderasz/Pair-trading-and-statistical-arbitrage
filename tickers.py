import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL for SSE listed companies
url = "https://stockanalysis.com/list/shanghai-stock-exchange/"

# Fetch the webpage
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Extract data from the table
data = []
# Find the table containing the stock data
table_rows = soup.find_all('tr')

for row in table_rows:
    cells = row.find_all('td')
    if len(cells) >= 6:  # Ensure we have enough cells for a valid row
        try:
            rank = cells[0].text.strip()
            ticker = cells[1].text.strip()
            company_name = cells[2].text.strip()
            market_cap = cells[3].text.strip()
            stock_price = cells[4].text.strip()
            change_percent = cells[5].text.strip()
            
            # Skip header rows or invalid data
            if rank.isdigit():
                # Add .SS suffix for Yahoo Finance compatibility
                ticker_with_suffix = ticker + ".SS"
                data.append({
                    'rank': int(rank),
                    'ticker': ticker_with_suffix,
                    'original_ticker': ticker,
                    'company_name': company_name,
                    'market_cap': market_cap,
                    'stock_price': stock_price,
                    'change_percent': change_percent
                })
        except (IndexError, ValueError):
            continue

# Create DataFrame
df = pd.DataFrame(data)
df.to_csv("sse_tickers.csv", index=False)
print("sse_tickers.csv created successfully.")