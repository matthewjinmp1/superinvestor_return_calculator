import json
from quickfs import QuickFS
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

key = '2218e167093c1a819264ceb3d6f4f8e7735caf49'
client = QuickFS(key)

nyse = client.get_supported_companies(country="US", exchange="NYSE")
nyse = [s[:-3] for s in nyse]

nasdaq = client.get_supported_companies(country="US", exchange="NASDAQ")
nasdaq = [s[:-3] for s in nasdaq]

assert set(nyse) & set(nasdaq) == set()

tickers = nyse + nasdaq

with open("tickers.json", "w") as file:
    json.dump(tickers, file)

