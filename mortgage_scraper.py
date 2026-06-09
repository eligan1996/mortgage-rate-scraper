# Title: Mortgage Rate Scraper to Google Sheets

# 1. Fetch the webpage
# 2. Parse the HTML
# 3. Extract all mortgage rate types and their values
# 4. Get current timestamp
# 5. Append a new row to Google Sheets with timestamp and rates

import requests
from bs4 import BeautifulSoup
import gspread
from datetime import datetime
from google.oauth2.service_account import Credentials

url = "https://www.freddiemac.com/pmms"
page = requests.get(url)
soup = BeautifulSoup(page.content,"html.parser")

rates = soup.find_all("p", class_="stat weight-bold")

for rate in rates:
    print(rate.text.strip())
    
scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file("credentials.json", scopes=scopes)
client = gspread.authorize(creds)

sheet = client.open("Mortgage Rates").sheet1

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
rate_30 = rates[0].text.strip()
rate_15 = rates[1].text.strip()

if sheet.row_count == 1 and sheet.cell(1,1).value is None:
    sheet.append_row(["Timestamp", "30 Year Rate", "15 Year Rate"])

sheet.append_row([now, rate_30, rate_15])

print("Connected successfully!")
print(f"30 Year Rate: {rate_30}")
print(f"15 Year Rate: {rate_15}")
print(f"Data appended to Google sh")