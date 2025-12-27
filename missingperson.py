from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import csv
import time
from selenium.webdriver.chrome.options import Options

# Update this path
CHROMEDRIVER_PATH = "C:/Users/gspra/Desktop/chromedriver.exe"
URL = "https://db.and.nic.in/missing/list.aspx"
CSV_FILE = "andaman_missing_persons.csv"

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(service=Service(CHROMEDRIVER_PATH), options=options)
driver.get(URL)
time.sleep(5)  # Wait for any dynamic content to load

# Attempt to extract the missing persons info (adjust XPath as needed)
rows = driver.find_elements(By.XPATH, "//table//tr")
if not rows:
    print("No table rows found—page may require login or dynamic rendering beyond this method.")
else:
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for row in rows:
            cols = [td.text.strip() for td in row.find_elements(By.TAG_NAME, "td")]
            if cols:
                writer.writerow(cols)
    print(f"Saved {len(rows)-1} entries to {CSV_FILE}")

driver.quit()

