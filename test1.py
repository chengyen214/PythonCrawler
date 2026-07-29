import requests
from bs4 import BeautifulSoup

url = "https://www.python.org"

html = requests.get(url).text

soup = BeautifulSoup(html, "lxml")

print(soup.title.text)