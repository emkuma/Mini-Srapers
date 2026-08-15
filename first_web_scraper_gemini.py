# The Book Price Tracker using Python.
import csv
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"  # Switched to secure HTTPS
print(f"2. Attempting to connect to: {url}")

# try:
#     # Adding a 5-second timeout so it doesn't freeze forever if blocked
#     response = requests.get(url, timeout=5) 
#     print(f"3. Connection successful! Status code: {response.status_code}")
    
#     html_preview = response.text[:200]
#     print("4. Here is the start of the HTML:")
#     print(html_preview)

# except requests.exceptions.Timeout:
#     print("Error: The website took too long to respond (Timeout).")
# except requests.exceptions.RequestException as e:
#     print(f"Error: Something went wrong with the request: {e}")
    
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
for book in books:
    # Find the title string inside the anchor tag
    title = book.h3.a["title"]
    
    # Find the text inside the price paragraph element
    price = book.find("p", class_="price_color").text
    
    
    print(f"Title: {title} | Price: {price.replace("Â£", "")}")

