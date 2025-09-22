import requests
from bs4 import BeautifulSoup
import time
import json
import os

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
}

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

start_time = time.time()

with open('managers.json', 'r') as f:
    managers = json.load(f)
managers = managers.keys()

with open('holdings.jsonl', 'w') as f:
    pass

for manager in managers:
    url = f'https://www.dataroma.com/m/hist/p_hist.php?f={manager}'
    response_history = requests.get(url, headers=headers)
    if response_history.status_code == 200:
        html_history = response_history.text
        soup = BeautifulSoup(html_history, 'lxml')  # Optional: using lxml for speed
        holdings = {}

        for row in soup.select("table#grid tbody tr"):
            period_cell = row.find("td", class_="period")
            if not period_cell:
                continue

            period = period_cell.get_text(strip=True)
            year = int(period[:4])
            month = int(period[-1]) * 3

            period = round(year + (month-3) / 12, 2)

            period_data = {}
            for sym_cell in row.find_all("td", class_="sym"):
                a_tag = sym_cell.find("a")
                if not a_tag:
                    continue
                stock = a_tag.get_text(strip=True)
                
                number = ""
                div = sym_cell.find("div")
                if div:
                    percent_text = list(div.stripped_strings)[1]
                    number = float(percent_text.split('%')[0])
                
                period_data[stock] = number
            holdings[period] = period_data 

        print(manager)
        with open('holdings.jsonl', 'a') as f:
            f.write(json.dumps({manager: holdings}) + "\n")
        
    else:
        print(f"Failed to retrieve history for manager {manager}. Status code: {response_history.status_code}")

    end_time = time.time()
    elapsed_time = end_time - start_time
    print("Total time taken: {:.2f} seconds".format(elapsed_time))
