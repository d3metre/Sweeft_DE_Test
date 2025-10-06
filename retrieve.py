import os
import requests
import json
from datetime import datetime
def retrieve_and_save(symbol, api_key, save_path):
    """
    Retrieves raw stock market data from alphavantage and saves a json file.

    Args:
        symbol: index of company
        api_key: alphavantage API key
        save_path: directory where json files are saved

    Returns:
        full_path: path to saved json file
    """
    current_date = datetime.today().strftime('%Y-%m-%d')

    # make an api call and save it to json
    url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={api_key}'
    r = requests.get(url)
    data = r.json()

    file_name = f'{symbol}_{current_date}.json'
    full_path = os.path.join(save_path, file_name)

    # save the json file to specified directory
    with open(full_path, 'w') as f:
        json.dump(data, f)

    #print(f"Saved {symbol} data to {full_path}")
    return full_path
