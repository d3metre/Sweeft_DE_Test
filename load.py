import sqlite3
import pandas as pd
from datetime import datetime


def df_to_database(df, symbol, db_path='databases/stock_data.db'):
    """
    Loads stock data into SQLite database.

    Args:

        df: pandas dataframe with stock data
        symbol: index of company
        db_path: path to database file
    """

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # create table if it doesn't already exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS stock_daily_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            date DATE NOT NULL,
            open_price REAL,
            high_price REAL,
            low_price REAL,
            close_price REAL,
            volume INTEGER,
            daily_change_percentage REAL,
            extraction_timestamp TIMESTAMP,
            UNIQUE(symbol, date)
        )
    ''')

    extraction_time = datetime.now()

    # add data, make sure there are no duplicates
    for _, row in df.iterrows():
        try:
            cursor.execute('''
                INSERT INTO stock_daily_data 
                (symbol, date, open_price, high_price, low_price, close_price, 
                 volume, daily_change_percentage, extraction_timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                symbol,
                str(row['date'].date()),
                float(row['open']),
                float(row['high']),
                float(row['low']),
                float(row['close']),
                int(row['volume']),
                float(row['daily_change_percentage']),
                extraction_time.strftime('%Y-%m-%d %H:%M:%S')
            ))
        except sqlite3.IntegrityError:
            # skip if duplicate
            pass

    conn.commit()
    conn.close()