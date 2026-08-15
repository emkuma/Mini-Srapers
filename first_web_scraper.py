# The Book Price Tracker using Python.
import csv
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"  # Switched to secure HTTPS
print(f"2. Attempting to connect to: {url}")
    
# 1. Feed the raw HTML into BeautifulSoup
response = requests.get(url, timeout=5) 
soup = BeautifulSoup(response.text, "html.parser")

# 2. Find the very first book container on the page
first_book = soup.find("article", class_="product_pod")

# 3. Extract the title from the link inside that container
# (We look at the 'title' attribute because the text inside the link is often cut off with '...')
book_title = first_book.h3.a["title"]

print(f"Success! The first book is: {book_title}")

# Add this to the bottom of your script
books = soup.find_all("article", class_="product_pod")
print(f"Found {len(books)} books on the page.")

# Append this to the script
scrape_results = []

for book in books:
    # Find the title string inside the anchor tag
    title = book.h3.a["title"]
    
    # Find the text inside the price paragraph element
    price = book.find("p", class_="price_color").text
    price = price.replace("Â£", "")
    
    # with open("books","a") as books_list:   
    print(f"Title: {title} | Price: {price.replace("Â£", "")}")
    scrape_results.append([title, price])
    
print(scrape_results)

with open("scrape_results.csv", "w", newline="", encoding="utf-8") as file:
    # 1. Initialize the writer object
    writer = csv.writer(file)
    
    # 2. Write all data rows at once
    writer.writerow(["Title", "Price"])
    writer.writerows(scrape_results)



