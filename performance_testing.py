periods = [2020, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}

holdings = {
    '2020': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}

def average(numbers):
    return sum(numbers) / len(numbers)

numbers = [1, 2, 6]
assert average(numbers) == 3

def weighted_average(numbers, weights):
    assert len(numbers) == len(weights)
    return sum(n * w for n, w in zip(numbers, weights)) / sum(weights)

numbers = [1, 2, 4]
weights = [4, 3, 5]
assert weighted_average(numbers, weights) == 2.5

def dict_average(d):
    return sum(d.values()) / len(d)

d = {
    1: 3, 
    2: 4, 
    3: 5
}
assert dict_average(d) == 4

def annualized_return(quarterly_returns):
    quarterly_return_product = 1
    num_quarters = 0
    for r in quarterly_returns.values():
        quarterly_return_product *= r
        num_quarters += 1
    return quarterly_return_product ** (4 / num_quarters)

quarterly_returns = {
    1: 1.1, 
    2: 0.9, 
    3: 1.2 
}
assert abs(annualized_return(quarterly_returns) - 1.2582) < 0.0001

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

assert convert_date('2020-11') == 2020.75
assert convert_date('2018-02') == 2018.0
assert convert_date('2019-05') == 2019.25
assert convert_date('2025-07') == 2025.5

data = {}
data['prices'] = {}
data['dividends'] = {}
new_tickers = ['GOOGL', 'NVDA', 'MSFT']
new_data = {
    'period_end_price': {
        'GOOGL': [101, 112, 124], 
        'NVDA': [823, 1023, 934], 
        'MSFT': [512, 623, 434] 
    }, 
    'dividends': {
        'GOOGL': [10, 11, 12], 
        'NVDA': [8, 10, 11], 
        'MSFT': [5, 6, 8] 
    }, 
    'period_end_date': {
        'GOOGL': ['2025-02', '2025-05', '2025-08'], 
        'NVDA': ['2025-03', '2025-06', '2025-09'], 
        'MSFT': ['2025-01', '2025-04', '2025-07']
    }
}

answer = {
    'prices': {
        'GOOGL': {
            2025.0: 101, 
            2025.25: 112, 
            2025.5: 124 
        }, 
        'NVDA': {
            2025.0: 823, 
            2025.25: 1023, 
            2025.5: 934 
        }, 
        'MSFT': {
            2025.0: 512, 
            2025.25: 623, 
            2025.5: 434 
        }, 
    }, 
    'dividends': {
        'GOOGL': {
            2025.0: 10, 
            2025.25: 11, 
            2025.5: 12 
        }, 
        'NVDA': {
            2025.0: 8, 
            2025.25: 10, 
            2025.5: 11 
        }, 
        'MSFT': {
            2025.0: 5, 
            2025.25: 6, 
            2025.5: 8 
        }, 
    }
}

def convert_data(data, new_tickers, new_data):
    for ticker in new_tickers:
        data['prices'][ticker] = {}
        data['dividends'][ticker] = {}

        prices = new_data['period_end_price'][ticker]
        dividends = new_data['dividends'][ticker]
        dates = new_data['period_end_date'][ticker]

        assert len(prices) == len(dividends) == len(dates)

        for price, dividend, date in zip(prices, dividends, dates):
            if price != 0:
                date = convert_date(date)
                data['prices'][ticker][date] = price
                data['dividends'][ticker][date] = dividend
    
    return data

assert convert_data(data, new_tickers, new_data) == answer

data = {
    'prices': {
        'GOOGL': {
            2025.0: 101, 
            2025.25: 112, 
            2025.5: 124 
        }, 
        'NVDA': {
            2025.0: 823, 
            2025.25: 1023, 
            2025.5: 934 
        }, 
        'MSFT': {
            2025.0: 512, 
            2025.25: 623, 
            2025.5: 434 
        }, 
    }, 
    'dividends': {
        'GOOGL': {
            2025.0: 10, 
            2025.25: 11, 
            2025.5: 12 
        }, 
        'NVDA': {
            2025.0: 8, 
            2025.25: 10, 
            2025.5: 11 
        }, 
        'MSFT': {
            2025.0: 5, 
            2025.25: 6, 
            2025.5: 8 
        }, 
    }
}

tickers = ['GOOGL', 'MSFT', 'NVDA']
answer = {
    'GOOGL': {
        2025.25: 123/101, 
        2025.5: 136/112 
    }, 
    'NVDA': {
        2025.25: 1033/823, 
        2025.5: 945/1023 
    }, 
    'MSFT': {
        2025.25: 629/512, 
        2025.5: 442/623 
    }, 
}

def calculate_returns(tickers, data):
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

    return returns

assert calculate_returns(tickers, data) == answer

tickers = ['GOOGL', 'MSFT', 'NVDA']
returns = {
    'GOOGL': {
        2025.25: 1.1, 
        2025.5: 1.3,
        2025.75: 1.2
    }, 
    'NVDA': {
        2025.25: 0.9, 
        2025.5: 1.5,
        2025.75: 1.7
    }, 
    'MSFT': {
        2025.25: 1.2, 
        2025.5: 0.8,
        2025.75: 1.5
    }, 
}

answer = {
    'GOOGL': {
        2025.25: (1.1*1.3*1.2)**(4/3), 
        2025.5: (1.3*1.2)**(4/2),
        2025.75: (1.2)**(4/1)
    }, 
    'NVDA': {
        2025.25: (0.9*1.5*1.7)**(4/3), 
        2025.5: (1.5*1.7)**(4/2),
        2025.75: (1.7)**(4/1)
    }, 
    'MSFT': {
        2025.25: (1.2*0.8*1.5)**(4/3), 
        2025.5: (0.8*1.5)**(4/2),
        2025.75: (1.5)**(4/1)
    }, 
}

def calculate_forward_returns(tickers, returns):
    forward_returns = {}
    for ticker in tickers:
        forward_returns1 = {}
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

        forward_returns[ticker] = forward_returns1

    return forward_returns

assert calculate_forward_returns(tickers, returns) == answer

def check_periods(periods):
    for period in periods:
        assert str(period).split('.')[1] in ('0', '25', '5', '75')

periods = ['2020.0', '2020.25', '2020.5', '2020.75']
check_periods(periods)

def calculate_active_weighted_returns(periods, holdings, returns):
    active_weighted_returns = {}
    for period in periods:

        period_returns = []
        period_weights = []
        for ticker, weight in holdings[str(period)].items():
            if ticker in returns and period in returns[ticker]:
                return1 = returns[ticker][period]
                period_returns.append(return1)
                period_weights.append(weight)

        if period_returns:
            active_weighted_returns[period] = weighted_average(period_returns, period_weights)
    
    return active_weighted_returns

periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}

holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}

answer = {
    2020.0: (1.1*10+1.15*20)/(10+20),
    2020.25: (0.9*5+1.05*14)/(5+14),
    2020.5: (50*0.7+13*1.3)/(50+13)
}

assert calculate_active_weighted_returns(periods, holdings, returns) == answer


def calculate_delayed_active_weighted_returns(periods, holdings, returns):

    active_weighted_delayed_returns = {}
    for period in periods:

        next_period = period + 0.25

        delayed_period_returns = []
        delayed_period_weights = []
        for ticker, weight in holdings[str(period)].items():
            if ticker in returns and period in returns[ticker]:
                if next_period in returns[ticker]:
                    delayed_period_returns.append(returns[ticker][next_period])
                    delayed_period_weights.append(weight)
        
        if delayed_period_returns:
            active_weighted_delayed_returns[next_period] = weighted_average(delayed_period_returns, delayed_period_weights)

    return active_weighted_delayed_returns

periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}

holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}

answer = {
    2020.25: (10*1.2+1.05*20)/(10+20),
    2020.5: (5*0.7+14*1.25)/(5+14)
}

assert calculate_delayed_active_weighted_returns(periods, holdings, returns) == answer


def get_top_holdings(periods, holdings):
    top_positions = {}
    for period in periods:
        period_holdings = holdings[str(period)]
        max_weight = max(period_holdings.values())
        for ticker, weight in period_holdings.items():
            if weight == max_weight:
                top_positions[period] = ticker
                break 
    return top_positions

periods = [2020.0, 2020.25, 2020.5]
holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20, 
        'NVDA': 30
    }, 
    '2020.25': {
        'MSFT': 23, 
        'GOOGL': 14, 
        'NVDA': 15
    }, 
    '2020.5': {
        'MSFT': 11, 
        'GOOGL': 34, 
        'NVDA': 12
    }, 
}

answer = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

assert get_top_holdings(periods, holdings) == answer


periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}
top_positions = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

answer = {
    2020.0: 1.5, 
    2020.25: 1.2, 
    2020.5: 1.25 
}

def get_top_active_weighted_returns(periods, returns, top_positions):
    result = {}
    for period in periods:
        ticker = top_positions[period]
        if ticker in returns and period in returns[ticker]:
            result[period] = returns[ticker][period]
    return result

assert get_top_active_weighted_returns(periods, returns, top_positions) == answer


periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}
top_positions = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

answer = {
    2020.25: 0.9,
    2020.5: 1.3
}

def get_top_active_weighted_returns_delayed(periods, returns, top_positions):
    result = {}
    for i in range(len(periods) - 1):
        curr_period = periods[i]
        next_period = periods[i + 1]
        ticker = top_positions[curr_period]
        if ticker in returns and next_period in returns[ticker]:
            result[next_period] = returns[ticker][next_period]
    return result

assert get_top_active_weighted_returns_delayed(periods, returns, top_positions) == answer


def get_annual_return(quarterly_returns):
    quarterly_return_product = 1
    num_quarters = 0
    for r in quarterly_returns.values():
        quarterly_return_product *= r
        num_quarters += 1
    return quarterly_return_product ** (4 / num_quarters)

quarterly_returns = {
    2020.0: 1.2,
    2020.25: 1.1,
    2020.5: 0.9
}

answer = (1.2*1.1*0.9)**(4/3)

assert get_annual_return(quarterly_returns) == answer


def get_passive_weighted_returns(periods, holdings, forward_returns):
    passive_weighted_returns = {}
    for period in periods:

        period_returns = []
        period_weights = [] 
        for ticker, weight in holdings[str(period)].items():
            if ticker in forward_returns and period in forward_returns[ticker]:
                forward_return = forward_returns[ticker][period]
                period_returns.append(forward_return)
                period_weights.append(weight)

        if period_returns:
            weighted_return = weighted_average(period_returns, period_weights)
            passive_weighted_returns[period] = weighted_return

    return passive_weighted_returns

periods = [2020.0, 2020.25, 2020.5]
forward_returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.15
    }, 
    'GOOGL': {
        2020: 1.12, 
        2020.25: 1.25, 
        2020.5: 1.2
    }, 
    'NVDA': {
        2020: 1.1, 
        2020.25: 1.3, 
        2020.5: 1.2
    }, 
}

holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}

answer = {
    2020.0: (10*1.1+20*1.12)/(10+20),
    2020.25: (5*1.3+14*1.25)/(14+5),
    2020.5: (50*1.2+13*1.15)/(50+13)
}

assert get_passive_weighted_returns(periods, holdings, forward_returns) == answer
        

def get_delayed_passive_weighted_returns(periods, holdings, forward_returns):
    delayed_passive_weighted_returns = {}
    for period in periods:
        next_period = period + 0.25

        delayed_returns = []
        delayed_weights = []
        for ticker, weight in holdings[str(period)].items():
            if ticker in forward_returns and period in forward_returns[ticker]:
                if next_period in forward_returns[ticker]:
                    delayed_returns.append(forward_returns[ticker][next_period])
                    delayed_weights.append(weight)

        if delayed_returns:
            delayed_return = weighted_average(delayed_returns, delayed_weights)
            delayed_passive_weighted_returns[next_period] = delayed_return

    return delayed_passive_weighted_returns


periods = [2020.0, 2020.25, 2020.5]
forward_returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.15
    }, 
    'GOOGL': {
        2020: 1.12, 
        2020.25: 1.25, 
        2020.5: 1.22
    }, 
    'NVDA': {
        2020: 1.1, 
        2020.25: 1.3, 
        2020.5: 1.2
    }, 
}

holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}

answer = {
    2020.25: (10*1.2+20*1.25)/(10+20), 
    2020.5: (5*1.2+14*1.22)/(5+14)
}

assert get_delayed_passive_weighted_returns(periods, holdings, forward_returns) == answer


def get_top_passive_weighted_returns(periods, forward_returns, top_positions):
    result = {}
    for period in periods:
        ticker = top_positions[period]
        if ticker in forward_returns and period in forward_returns[ticker]:
            result[period] = forward_returns[ticker][period]
    return result

periods = [2020.0, 2020.25, 2020.5]
forward_returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}
top_positions = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

answer = {
    2020.0: 1.5, 
    2020.25: 1.2, 
    2020.5: 1.25
}

assert get_top_passive_weighted_returns(periods, forward_returns, top_positions) == answer


def get_delayed_top_passive_weighted_returns_delayed(periods, forward_returns, top_positions): 
    result = {}
    for i in range(len(periods) - 1):
        curr_period = periods[i]
        next_period = periods[i + 1]
        ticker = top_positions[curr_period]
        if ticker in forward_returns and next_period in forward_returns[ticker]:
            result[next_period] = forward_returns[ticker][next_period]
    return result


periods = [2020.0, 2020.25, 2020.5]
forward_returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}
top_positions = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

answer = {
    2020.25: 0.9, 
    2020.5: 1.3, 
}

assert get_delayed_top_passive_weighted_returns_delayed(periods, forward_returns, top_positions) == answer


def get_siloed_returns(periods, holdings, returns):

    siloed_returns = {}
    for current_period in periods:
        
        period_returns = []
        for past_period in holdings:
            return_silo = []
            weights = []
            if float(past_period) <= current_period:
                for ticker, weight in holdings[str(past_period)].items():
                    if ticker in returns and current_period in returns[ticker]:
                        Return = returns[ticker][current_period]
                        return_silo.append(Return)
                        weights.append(weight)

            if return_silo:
                average_return = weighted_average(return_silo, weights)
                period_returns.append(average_return)
            
        if period_returns:
            average_return = sum(period_returns) / len(period_returns)
            siloed_returns[current_period] = average_return

    return siloed_returns


periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}

holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}

answer = {
    2020.0: (10*1.1+20*1.15)/(10+20), 
    2020.25: ((10*1.2+20*1.05)/(10+20)+(5*0.9+14*1.05)/(5+14))/2,
    2020.5: ((10*1.3+20*1.25)/(10+20)+(5*0.7+14*1.25)/(5+14)+(50*0.7+13*1.3)/(50+13))/3
}

assert get_siloed_returns(periods, holdings, returns) == answer


def get_top_siloed_returns(periods, top_positions, returns):
    siloed_top_returns = {}
    for current_period in periods:
        
        period_top_return = []
        for past_period in periods:
            top_return_silo = []
            if past_period <= current_period:
                top_ticker = top_positions[past_period]
                if top_ticker in returns and current_period in returns[top_ticker]:
                    top_return_silo.append(returns[top_ticker][current_period])

            if top_return_silo:
                average_top_return = average(top_return_silo)
                period_top_return.append(average_top_return)
        
        if period_top_return:
            average_return = sum(period_top_return) / len(period_top_return)
            siloed_top_returns[current_period] = average_return

    return siloed_top_returns


periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.3
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}
top_positions = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

answer = {
    2020.0: 1.5, 
    2020.25: (1.2+0.9)/2, 
    2020.5: (1.3+1.25+0.7)/3 
}

assert get_top_siloed_returns(periods, top_positions, returns) == answer


def get_valid_tickers(holdings, available_tickers):
    tickers = set()
    for quarter in holdings.values():
        for ticker in quarter:
            if ticker in available_tickers:
                tickers.add(ticker)
    tickers = list(tickers)

    return tickers


holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}
available_tickers = {'META', 'NVDA', 'GOOGL'}

answer = {'NVDA', 'GOOGL'}

assert set(get_valid_tickers(holdings, available_tickers)) == answer


def get_new_tickers(tickers, tickers_gotten):
    new_tickers = []
    for ticker in tickers:
        if ticker not in tickers_gotten:
            new_tickers.append(ticker)
    
    return new_tickers


tickers = ['GOOGL', 'MSFT', 'NVDA']
tickers_gotten = {'MSFT', 'META'}
answer = ['GOOGL', 'NVDA']

assert get_new_tickers(tickers, tickers_gotten) == answer


def get_periods(holdings):
    periods = [float(period) for period in holdings.keys()]
    periods.sort()

    return periods


holdings = {
    '2020.0': {
        'MSFT': 10, 
        'GOOGL': 20
    }, 
    '2020.25': {
        'NVDA': 5, 
        'GOOGL': 14
    }, 
    '2020.5': {
        'NVDA': 50, 
        'MSFT': 13
    }, 
}
answer = [2020.0, 2020.25, 2020.5]

assert get_periods(holdings) == answer


def get_top_siloed_delayed_returns(periods, top_positions, returns):
    siloed_top_returns = {}
    for current_period in periods:
        
        period_top_return = []
        for past_period in periods:
            top_return_silo = []
            if past_period < current_period:
                top_ticker = top_positions[past_period]
                if top_ticker in returns and current_period in returns[top_ticker]:
                    top_return_silo.append(returns[top_ticker][current_period])

            if top_return_silo:
                average_top_return = average(top_return_silo)
                period_top_return.append(average_top_return)
        
        if period_top_return:
            average_return = sum(period_top_return) / len(period_top_return)
            siloed_top_returns[current_period] = average_return

    return siloed_top_returns


periods = [2020.0, 2020.25, 2020.5]
returns = {
    'MSFT': {
        2020: 1.1, 
        2020.25: 1.2, 
        2020.5: 1.35
    }, 
    'GOOGL': {
        2020: 1.15, 
        2020.25: 1.05, 
        2020.5: 1.25
    }, 
    'NVDA': {
        2020: 1.5, 
        2020.25: 0.9, 
        2020.5: 0.7
    }, 
}
top_positions = {
    2020.0: 'NVDA',
    2020.25: 'MSFT',
    2020.5: 'GOOGL'
}

answer = {
    2020.25: (0.9)/1, 
    2020.5: (1.35+0.7)/2 
}

assert get_top_siloed_delayed_returns(periods, top_positions, returns) == answer

def split_periods(periods):

    mid_index = len(periods) // 2
    first_periods = periods[:mid_index]
    last_periods = periods[mid_index:]

    return first_periods, last_periods

periods = [2020.0, 2020.25, 2020.5, 2020.75]
assert split_periods(periods) == ([2020.0, 2020.25], [2020.5, 2020.75])

periods = [2020.0, 2020.25, 2020.5, 2020.75, 2021.0]
assert split_periods(periods) == ([2020.0, 2020.25], [2020.5, 2020.75, 2021.0])

periods = [2020.0, 2020.25, 2020.5, 2020.75, 2021.0, 2021.25]
assert split_periods(periods) == ([2020.0, 2020.25, 2020.5], [2020.75, 2021.0, 2021.25])




