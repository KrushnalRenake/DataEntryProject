# DataEntryProject
# 🏠 Zillow Data Scraper & Google Form Automation

This is a **Python learning project** that demonstrates web scraping and browser automation.  
The script scrapes property listing data from a Zillow‑style website and automatically submits the collected data into a Google Form using Selenium.

---

## 📌 Project Description

The project performs the following steps:

- Scrapes real estate listings from a Zillow clone website
- Extracts:
  - Property address
  - Monthly rent price
  - Listing URL
- Automates Google Form submission for each property record

This project is built to practice **real‑world automation, web scraping, and form handling** using Python.

---

## 🛠️ Technologies & Libraries Used

- **Python**
- **BeautifulSoup (bs4)** – HTML parsing
- **Requests** – HTTP requests
- **Selenium WebDriver** – Browser automation
- **Google Chrome** – Automated browser

---

## ✨ Features

- Scrapes multiple property listings in one run
- Cleans and formats extracted data
- Automatically fills and submits Google Forms
- Uses XPath for precise element handling
- End‑to‑end automation workflow

---

## 🧠 Learning Outcomes

This project helped me learn and practice:

- Web scraping using BeautifulSoup
- Extracting structured data from HTML
- Browser automation with Selenium
- Handling dynamic web elements
- Automating repetitive data entry tasks

---

## 🔄 Workflow

1. Send HTTP request to the Zillow clone website
2. Parse page content using BeautifulSoup
3. Extract address, price, and listing link
4. Launch Chrome browser using Selenium
5. Open Google Form
6. Fill form fields with scraped data
7. Submit form and move to next record

---

## ▶️ How to Run the Project

### 1️⃣ Install Required Packages
```bash
pip install requests beautifulsoup4 selenium
