
#Task 3
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import pandas as pd
import json

#set up Chrome WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)


driver.get("https://books.toscrape.com/")

#Find all book listings
books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

#Check number of books found
print("Number of books:", len(books))

#store book info
results = []

# Loop through each book
for book in books:

    #get title
    title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")

    #price
    price = book.find_element(By.CSS_SELECTOR, "p.price_color").text

    #star rating
    rating_class = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class")
    rating = rating_class.split()[-1]

    #store info in a dictionary
    book_info = {
        "Title": title,
        "Price": price,
        "Rating": rating
    }

    
    results.append(book_info)

df = pd.DataFrame(results)
print(df)
#closes browser
#driver.quit() - end of task 3 


#Task 4 
df.to_csv("assignment8/get_books.csv", index=False)
with open("assignment8/get_books.json", "w") as file:
    json.dump(results, file, indent=4)

driver.quit()

