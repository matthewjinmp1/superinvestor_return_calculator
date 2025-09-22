from quickfs import QuickFS
import json
import time
import os
from quickfs_key import key # import your personal key

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

def average(numbers):
    return sum(numbers) / len(numbers)

def weighted_average(numbers, weights):
    assert len(numbers) == len(weights)
    return sum(n * w for n, w in zip(numbers, weights)) / sum(weights)

start_time = time.time()

client = QuickFS(key)

print(client.get_usage())

def convert_date(date):
    assert len(date) == 7
    year = int(date[:4])
    assert 1980 <= year <= 2025
    month = int(date[5:])
    assert 1 <= month <= 12
    quarter = (month-1) // 3
    assert 0 <= quarter <= 3
    date = round(year + quarter * 0.25, 2)
    assert int(date) == year
    return date 

with open('managers.json', 'r') as f:
    managers = json.load(f)

with open('tickers.json', 'r') as f:
    available_tickers = json.load(f)
available_tickers = set(available_tickers)

memo_data = {}

with open('holdings.jsonl', 'r') as file:
    for line in file:
        holdings = json.loads(line)
        symbol = list(holdings.keys())[0]
        manager = managers[symbol]

        holdings = holdings[symbol]
        periods = [float(period) for period in holdings.keys()]
        periods.sort()
        start_period = periods[0]
        end_period = periods[-1]

        tickers = set()
        for quarter in holdings.values():
            for ticker in quarter:
                if ticker in available_tickers:
                    tickers.add(ticker)
        tickers = list(tickers)
        
        metrics = ['period_end_price', 'dividends', 'period_end_date']
        period = f"FQ-100:FQ"
        data = client.get_data_batch(tickers, metrics, period)

        data_dict = {}
        data_dict['prices'] = {}
        data_dict['dividends'] = {}
        for ticker in tickers:
            data_dict['prices'][ticker] = {}
            data_dict['dividends'][ticker] = {}

            prices = data['period_end_price'][ticker]
            dividends = data['dividends'][ticker]
            dates = data['period_end_date'][ticker]

            assert len(prices) == len(dividends) == len(dates)

            for price, dividend, date in zip(prices, dividends, dates):
                if price != 0:
                    date = convert_date(date)
                    data_dict['prices'][ticker][date] = price
                    data_dict['dividends'][ticker][date] = dividend
        data = data_dict

        returns = {}
        for ticker in tickers:
            prices = data['prices'][ticker]
            dividends = data['dividends'][ticker]

            assert set(prices.keys()) == set(dividends.keys())

            return_factors = {}
            for quarter in prices:

                previous_quarter = quarter - 0.25
                if previous_quarter not in prices:
                    continue

                previous_price = prices[previous_quarter]
                current_price = prices[quarter]
                dividend = dividends[quarter]

                return_factor = (current_price + dividend) / previous_price 
                return_factors[quarter] = return_factor

            returns[ticker] = return_factors

        forward_returns = {}
        forward_quarterized_returns = {}
        for ticker in tickers:
            forward_returns1 = {}
            forward_quarterized_returns1 = {}
            returns1 = returns[ticker]
            quarters = list(returns1.keys())
            quarters.sort()
            set_quarters = set(quarters)

            for quarter in quarters:

                product = 1
                quarter_count = 0

                quarter_out = quarter
                while quarter_out in set_quarters:

                    product *= returns1[quarter_out]
                    quarter_out += 0.25
                    assert quarter_out % 0.25 == 0
                    quarter_count += 1
                
                if quarter_count != 0:
                    forward_returns1[quarter] = product ** (4 / quarter_count)
                    forward_quarterized_returns1[quarter] = product ** (1 / quarter_count)

            forward_returns[ticker] = forward_returns1
            forward_quarterized_returns[ticker] = forward_quarterized_returns1

        average_quarterly_returns = {}
        average_weighted_quarterly_returns = {}
        average_delayed_active_returns = {}
        top_position_returns = {}
        for period in periods:

            assert str(period).split('.')[1] in ('0', '25', '5', '75')
            next_period = period + 0.25

            period_returns = []
            period_weights = []
            delayed_period_returns = []
            delayed_period_weights = []
            for ticker, weight in holdings[str(period)].items():
                if ticker in returns and period in returns[ticker]:
                    return1 = returns[ticker][period]
                    period_returns.append(return1)
                    period_weights.append(weight)

                    if next_period in returns[ticker]:
                        delayed_period_returns.append(returns[ticker][next_period])
                        delayed_period_weights.append(weight)

            if period_returns:
                average_quarterly_returns[period] = average(period_returns)
                average_weighted_quarterly_returns[period] = weighted_average(period_returns, period_weights)

                max_weight = max(period_weights)
                top_position = period_weights.index(max_weight)
                top_position_returns[period] = period_returns[top_position]
            
            if delayed_period_returns:
                average_delayed_active_returns[next_period] = weighted_average(delayed_period_returns, delayed_period_weights)
        
        def annualized_return(quarterly_returns):
            quarterly_return_product = 1
            num_quarters = 0
            for r in quarterly_returns.values():
                quarterly_return_product *= r
                num_quarters += 1
            return quarterly_return_product ** (4 / num_quarters)

        active_return = annualized_return(average_quarterly_returns)
        active_weighted_return = annualized_return(average_weighted_quarterly_returns)
        average_delayed_active_return = annualized_return(average_delayed_active_returns)

        passive_weighted_returns = {}
        delayed_passive_weighted_returns = {}
        passive_weighted_returns_quarterized = {}
        top_position_returns_passive = {}
        for period in periods:
            next_period = period + 0.25

            period_returns = []
            delayed_returns = []
            period_weights = [] 
            delayed_weights = []
            quarterized_returns = []
            for ticker, weight in holdings[str(period)].items():
                if ticker in forward_returns and period in forward_returns[ticker]:
                    forward_return = forward_returns[ticker][period]
                    forward_quarterized_return = forward_quarterized_returns[ticker][period]
                    period_returns.append(forward_return)
                    period_weights.append(weight)
                    quarterized_returns.append(forward_quarterized_return)

                    if next_period in forward_returns[ticker]:
                        delayed_returns.append(forward_returns[ticker][next_period])
                        delayed_weights.append(weight)

            if period_returns:
                weighted_return = weighted_average(period_returns, period_weights)
                average_quarterized_return = weighted_average(quarterized_returns, period_weights)
                passive_weighted_returns[period] = weighted_return
                passive_weighted_returns_quarterized[period] = average_quarterized_return

                max_weight = max(period_weights)
                top_position = period_weights.index(max_weight)
                top_position_returns[period] = period_returns[top_position]
            
            if delayed_returns:
                delayed_return = weighted_average(delayed_returns, delayed_weights)
                delayed_passive_weighted_returns[next_period] = delayed_return
        
        def dict_average(d):
            return sum(d.values()) / len(d)
        
        average_passive_weighted_return = dict_average(passive_weighted_returns)
        average_delayed_passive_weighted_return = dict_average(delayed_passive_weighted_returns)
        average_top_position_return = dict_average(top_position_returns)

        average_passive_weighted_return_quarterized = annualized_return(passive_weighted_returns_quarterized)

        print(manager)
        print(start_period)
        print(end_period)

        print(average_passive_weighted_return)
        print(average_delayed_passive_weighted_return)
        print(average_top_position_return)

        print(active_weighted_return)
        print(average_delayed_active_return)

        end_time = time.time()
        total_time = end_time - start_time
        print("Total time:", total_time)
        print()

