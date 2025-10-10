from quickfs import QuickFS
import json
import time
import os
from quickfs_key import key
from performance_testing import (
    dict_average, convert_data, calculate_returns, calculate_forward_returns, check_periods, get_valid_tickers, get_new_tickers, 
    calculate_active_weighted_returns, calculate_delayed_active_weighted_returns, get_top_holdings, get_top_active_weighted_returns, 
    get_top_active_weighted_returns_delayed, get_annual_return, get_passive_weighted_returns, get_delayed_passive_weighted_returns, 
    get_top_passive_weighted_returns, get_delayed_top_passive_weighted_returns_delayed, get_siloed_returns, get_top_siloed_returns, 
    get_periods, get_top_siloed_delayed_returns, split_periods
)

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

start_time = time.time()

client = QuickFS(key)

print(client.get_usage())

with open('managers.json', 'r') as f:
    managers = json.load(f)

with open('tickers.json', 'r') as f:
    available_tickers = json.load(f)
available_tickers = set(available_tickers)

data = {}
data['prices'] = {}
data['dividends'] = {}
tickers_gotten = set()

with open('holdings.jsonl', 'r') as file:
    for line in file:
        holdings = json.loads(line)
        symbol = list(holdings.keys())[0]
        manager = managers[symbol]

        holdings = holdings[symbol]
        periods = get_periods(holdings)
        start_period = periods[0]
        end_period = periods[-1]

        first_periods, last_periods = split_periods(periods)

        tickers = get_valid_tickers(holdings, available_tickers)
        new_tickers = get_new_tickers(tickers, tickers_gotten)
        
        metrics = ['period_end_price', 'dividends', 'period_end_date']
        period = f"FQ-100:FQ"
        new_data = client.get_data_batch(new_tickers, metrics, period)
        tickers_gotten |= set(new_tickers)

        data = convert_data(data, new_tickers, new_data)
        returns = calculate_returns(tickers, data)
        forward_returns = calculate_forward_returns(tickers, returns)

        print(manager)
        for periods in [first_periods, last_periods]:
            if periods == first_periods:
                print('first periods')
            else:
                print('last periods')

            check_periods(periods)
            top_positions = get_top_holdings(periods, holdings)

            active_weighted_returns = calculate_active_weighted_returns(periods, holdings, returns)
            delayed_active_weighted_returns = calculate_delayed_active_weighted_returns(periods, holdings, returns)
            top_active_weighted_returns = get_top_active_weighted_returns(periods, returns, top_positions)
            top_active_weighted_returns_delayed = get_top_active_weighted_returns_delayed(periods, returns, top_positions)

            average_active_weighted_return = get_annual_return(active_weighted_returns)
            average_delayed_active_weighted_return = get_annual_return(delayed_active_weighted_returns)
            average_top_active_weighted_return = get_annual_return(top_active_weighted_returns)
            average_top_active_weighted_return_delayed = get_annual_return(top_active_weighted_returns_delayed)

            passive_weighted_returns = get_passive_weighted_returns(periods, holdings, forward_returns)
            delayed_passive_weighted_returns = get_delayed_passive_weighted_returns(periods, holdings, forward_returns)
            passive_top_position_returns = get_top_passive_weighted_returns(periods, forward_returns, top_positions)
            delayed_passive_top_position_returns = get_delayed_top_passive_weighted_returns_delayed(periods, forward_returns, top_positions)

            average_passive_return = dict_average(passive_weighted_returns)
            average_delayed_passive_weighted_return = dict_average(delayed_passive_weighted_returns)
            average_passive_top_position_return = dict_average(passive_top_position_returns)
            average_delayed_passive_top_position_return = dict_average(delayed_passive_top_position_returns)
            
            siloed_returns = get_siloed_returns(periods, holdings, returns)
            siloed_top_returns = get_top_siloed_returns(periods, top_positions, returns)
            top_siloed_delayed_returns = get_top_siloed_delayed_returns(periods, top_positions, returns)

            average_siloed_return = get_annual_return(siloed_returns)
            average_siloed_top_return = get_annual_return(siloed_top_returns)
            average_top_siloed_delayed_return = get_annual_return(top_siloed_delayed_returns)

            # print(start_period)
            # print(end_period)

            # print(average_passive_return)
            # print(average_delayed_passive_weighted_return)
            # print(average_passive_top_position_return)
            # print(average_delayed_passive_top_position_return)

            # print(average_siloed_return)
            # print(average_siloed_top_return)
            # print(average_top_siloed_delayed_return)

            print(average_active_weighted_return)
            # print(average_delayed_active_weighted_return)
            print(average_top_active_weighted_return)
            # print(average_top_active_weighted_return_delayed)

            end_time = time.time()
            total_time = end_time - start_time
            # print("Total time:", total_time)
            # print()
