# Mortgage Rate Scraper to Google Sheets

## Description
In this project, python will scrape mortgage interest rates from a public website and automatically update a Google Sheet with the latest rates. It can handle multiple mortgage types and can be run multiples times a day.  The link to the site is: https://www.freddiemac.com/pmms

## Requirements
- Python 3
- requests library
- Beautifulsoup library
- gspread library
- google-auth library
- A Google account

## Installation
Install the required dependencies using pip:
- pip3 install requests beautifulsoup4
- pip3 install gspread google-auth


## Setup
1. Go to https://console.cloud.google.com and create a new project
2. Enable Google Sheets API and Google Drive API
3. Create a Service Account and download the JSON credentials file
4. Rename the credentials file to credentials.json and place it in the project folder
5. Create a new Google Sheet named "Mortgage Rates"
6. Share the Google Sheet with the service account email from credentials.json

Note:  ⚠️ Never share or commit your credentials.json file. 
Add it to your .gitignore to keep it secure.

## How to run:  
- After installation, navigate to the project folder and run the command below.

## Commands
python3 mortgage_scraper.py

## Current Limitations
- Freddie Mac updates rates weekly not multiple times a day
- Only tracks 30 year and 15 year fixed rates

## Future Improvements
- Add email alert when rates change
- Track additional mortgage types
- Schedule script to run automatically daily

## Output
- Appends a new row to the "Mortgage Rates" Google Sheet with:
  - Timestamp
  - 30 Year Fixed Rate
  - 15 Year Fixed Rate

## Acknowledgements
- Built with guidance and assistance from Claude Ai.