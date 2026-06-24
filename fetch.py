import yfinance as yf
import pandas as pd
import mysql.connector

# Download Data
symbol = "RELIANCE.NS"

df = yf.download(
    symbol,
    period="30d",
    interval="5m"
)

# Reset Index
df = df.reset_index()

# Remove extra index column if exists
if ('index', '') in df.columns:
    df = df.drop(columns=[('index', '')])

# Rename Columns
df.columns = [
    'Datetime',
    'Close',
    'High',
    'Low',
    'Open',
    'Volume'
]

# Remove timezone
df['Datetime'] = pd.to_datetime(df['Datetime'])
df['Datetime'] = df['Datetime'].dt.tz_localize(None)

print(df.head())

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="543211",
    database="stockdb"
)

cursor = conn.cursor()
print("Total Rows:", len(df))

# Insert Data
for _, row in df.iterrows():

    cursor.execute(
        """
        INSERT IGNORE INTO stock_prices(
            stock_symbol,
            datetime_stamp,
            open_price,
            high_price,
            low_price,
            close_price,
            volume
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            symbol,
            row['Datetime'],
            float(row['Open']),
            float(row['High']),
            float(row['Low']),
            float(row['Close']),
            int(row['Volume'])
        )
    )

conn.commit()

print("Data Inserted Successfully")

cursor.close()
conn.close()
from datetime import datetime

with open("fetch_log.txt", "a") as f:
    f.write(f"Success : {datetime.now()}\n")