#I mporting required packages 
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import requests
import time

# Constants
URL = "Your Form Link"
ZILLIOW_URL = "Zillow URL"

# Data Scraping using BeautifulSoup
response = requests.get(ZILLIOW_URL)
soup = BeautifulSoup(response.text, "html.parser")
properties = soup.find_all(id = "zpid_2056905294")
links = []
prices = []
addresses = []
for i in properties:
    link = i.find("a").get("href")
    address = i.find("address").get_text(strip=True) 
    address = address.replace("|","")
    price = i.find("span").get_text(strip=True)
    if "+" in price:
        price = price.split("+")[0]
    else:
        price = price.split("/mo")[0]
    links.append(link)
    addresses.append(address)
    prices.append(price)

# Setting up the chrome options to keep website open while processing
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(chrome_options)

driver.get(URL)

driver.maximize_window()
print(len(links))

for i in range(0, len(links)-1):
  '''
  Processing the records one by one
  '''
    print(f"Processing {i}th Record")
    driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input').send_keys(addresses[i])
    driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input').send_keys(prices[i])
    driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input').send_keys(links[i])
    driver.find_element(By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span').click()
    time.sleep(1)
    driver.find_element(By.XPATH,'/html/body/div[1]/div[2]/div[1]/div/div[4]/a').click()
    time.sleep(1)

print("All records are processed")

driver.quit()
