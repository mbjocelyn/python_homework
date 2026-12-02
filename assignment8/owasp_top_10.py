
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import pandas as pd


service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)


driver.get("https://top10.owasp.org/2025/")

# Find the top 10 vulnerabilities using XPath
vulnerabilities = driver.find_elements(
    By.XPATH,
    "//a[contains(normalize-space(.), ':2025 - ')]"
)


results = []

# Loop through each vulnerability
for vulnerability in vulnerabilities:

    # vulnerability title
    title = vulnerability.text.strip()

    # link
    link = vulnerability.get_attribute("href")

    # Create a dictionary for each vulnerability
    vulnerability_info = {
        "Title": title,
        "Link": link
    }

    
    results.append(vulnerability_info)

print(results)


df = pd.DataFrame(results)
print(df)


df.to_csv("assignment8/owasp_top_10.csv", index=False)

driver.quit()
