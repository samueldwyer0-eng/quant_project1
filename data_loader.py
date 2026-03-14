#stores stock data
#current status - captures stock data of a single stock
#next steps - captures stock data of all stocks on NYSE

import yfinance as yf
import pandas as pd
import numpy as np

# 1. Download data (using AAPL as example)

# 1. Define tickers (Replace with a full list if needed, e.g., from a CSV)
# For demonstration, using a few NYSE stocks
tickers = ['SPY', 'QQQ','AAPL', 'MSFT', 'GOOGL', 'AMZN', 'META', 'TSLA', 'NVDA', 'BRK.B', 'JPM', 'JNJ',
    'UNH', 'V', 'PG', 'MA', 'HD', 'CVX', 'ABBV', 'MRK', 'BAC', 'KO',
    'PFE', 'PEP', 'TMO', 'DIS', 'AVGO', 'CSCO', 'ADBE', 'CRM', 'NFLX', 'CMCSA',
    'XOM', 'WMT', 'WFC', 'TMUS', 'INTC', 'PYPL', 'VZ', 'TXN', 'ADSK', 'QCOM',
    'BMY', 'AMGN', 'INTU', 'COP', 'NKE', 'HON', 'MDT', 'NEE', 'IBM', 'GE',
    'AMD', 'LMT', 'GS', 'C', 'AXP', 'CAT', 'SPGI', 'DE', 'LOW', 'RTX',
    'MS', 'BKNG', 'GILD', 'SBUX', 'MDLZ', 'PLD', 'CL', 'VRTX', 'MMC', 'ADI',
    'ISRG', 'ADP', 'CME', 'FCX', 'PNC', 'FISV', 'EL', 'SHW', 'AMAT', 'AI',
    'DHR', 'REGN', 'EOG', 'TGT', 'MU', 'SYK', 'MO', 'GM', 'USB', 'CHTR',
    'BDX', 'AMT', 'CI', 'NOC', 'F', 'ITW', 'T', 'DD', 'AFL', 'MET'
]



# 2. Download daily data
data = yf.download(tickers, period='1d', interval='1d', group_by='ticker')

# 3. Restructure to [Date | Ticker | Open | High | Low | Close | Volume]
# Note: 'group_by=ticker' creates a MultiIndex, .stack() brings ticker to column
all_data = []
for ticker in tickers:
    # Handle potential empty data for a specific ticker
    if ticker in data.columns.levels[0]:
        df = data[ticker].copy()
        df['ticker'] = ticker
        all_data.append(df)

# Combine, clean up date index, and reorder columns
final_df = pd.concat(all_data).reset_index()
final_df = final_df[['Date', 'ticker', 'Open', 'High', 'Low', 'Close', 'Volume']]

# 4. Display result
print(final_df)
