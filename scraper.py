import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")

data = []

for quote in quotes:
    data.append(quote.text)

print("Quotes found:", len(data))

df = pd.DataFrame(data, columns=["Quote"])

df.to_csv("data.csv", index=False)

print("CSV saved successfully")