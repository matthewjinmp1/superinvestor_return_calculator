import requests
from bs4 import BeautifulSoup
import time
import json

url = 'https://www.dataroma.com/m/managers.php'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'
}

start_time = time.time()

response = requests.get(url, headers=headers)
if response.status_code == 200:
    html = response.text
    soup = BeautifulSoup(html, 'lxml')
    
    managers = {}
    for row in soup.select("table#grid tbody tr"):
        manager_cell = row.find("td", class_="man")
        if manager_cell:
            a_tag = manager_cell.find("a")
            href = a_tag.get("href") if a_tag else None
            symbol = href.split('=')[-1]
            name = a_tag.text.strip() if a_tag else ''
            managers[symbol] = name
             
    print(managers)
    with open("managers.json", "w") as f:
        json.dump(managers, f, indent=4)
else:
    print(f"Failed to retrieve the page. Status code: {response.status_code}")

end_time = time.time()
elapsed_time = end_time - start_time
print("Total time taken: {:.2f} seconds".format(elapsed_time))
