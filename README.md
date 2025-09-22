This project get superinvestor holdings from Dataroma over the past 20 years. It also gets price and dividend infortmation from Quickfs to calculate total return. It then calculate the total returns of each superinvestor under different scenerios. 

You will need a premium Quickfs subscription to get Quickfs data. 

Steps to setup: 
1. Run managers.py to get a managers.json file containing the superinvestor manager names. 
2. Run holdings.py to get a holdings.jsonl file containing the superinvestor holdings history with tickers and weights. 
3. Run tickers.py to get a tickers.json containing Quickfs' supported tickers for NYSE and NASDAQ. 
4. Run performance.py to get the performance of each superinvestor under different scenarios. 

The different scenarios:
1. Active return includes both buys and sells. Each period only measure a quarter out. 
2. Passive return mean that the positions for each period are held until present, so no selling. 
3. Delayed returns mean the holdings are delayed by one quarter to make it more realistic because these superinvestors only have to report their holdings an average of 90 days after they aquire them. 
4. Top position return just captures the return of the biggest position at the time. 
