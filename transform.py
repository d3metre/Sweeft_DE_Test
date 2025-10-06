import pandas as pd
import json
def json_to_dataframe(file_path):
    """
    Converts JSON file with raw data to a cleaned pandas dataframe.

    Args:
        file_path: directory where json files are

    Returns:
        df: pandas dataframe
    """

    with open(file_path, 'r') as f:
        data = json.load(f)

    time_series = data['Time Series (Daily)']
    df = pd.DataFrame.from_dict(time_series, orient='index')

    # transform the raw dictionary into a dataframe
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()
    df = df.reset_index()

    # rename columns
    df = df.rename(columns={
        "1. open": "open",
        "2. high": "high",
        "3. low": "low",
        "4. close": "close",
        "5. volume": "volume",
        "index": "date"
    })

    # convert columns to assigned types
    df = df.astype({
        "open": "float",
        "high": "float",
        "low": "float",
        "close": "float",
        "volume": "int"
    })

    df["daily_change_percentage"] = ((df["close"] - df["open"]) / df["open"]) * 100

    return df