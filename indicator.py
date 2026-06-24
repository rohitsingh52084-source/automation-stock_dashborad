import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="543211",
    database="stockdb"
)

query = """
SELECT *
FROM stock_prices
ORDER BY datetime_stamp
"""

df = pd.read_sql(query, conn)

print(df.head())
print(df.shape)

print("Current Price:", df['close_price'].iloc[-1])
print("Day High:", df['high_price'].max())
print("Day Low:", df['low_price'].min())
print("Average Volume:", int(df['volume'].mean()))

conn.close()