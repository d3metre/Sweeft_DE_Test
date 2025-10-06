import requests
import time
from transform import json_to_dataframe
from retrieve import retrieve_and_save
from load import df_to_database


def run_etl_pipeline():
    api_key = 'not included for privacy'
    symbols = ['AAPL', 'GOOG', 'MSFT']
    save_path = "raw_data/"

    for symbol in symbols:
        full_path = retrieve_and_save(symbol, api_key, save_path)
        df = json_to_dataframe(full_path)
        df_to_database(df, symbol)

        # to avoid api request limits
        time.sleep(15)
        # print(f"\nData for {symbol}:")
        # print(df.head())


if __name__ == "__main__":
    run_etl_pipeline()