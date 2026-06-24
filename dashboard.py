import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px

st.title("📈 Stock Analytics Dashboard")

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

# KPI Cards
current_price = df['close_price'].iloc[-1]
day_high = df['high_price'].max()
day_low = df['low_price'].min()
avg_volume = int(df['volume'].mean())

col1, col2, col3, col4 = st.columns(4)

col1.metric("Current Price", round(current_price, 2))
col2.metric("Day High", round(day_high, 2))
col3.metric("Day Low", round(day_low, 2))
col4.metric("Avg Volume", avg_volume)

# Price Chart
fig = px.line(
    df,
    x='datetime_stamp',
    y='close_price',
    title='Close Price Trend'
)

st.plotly_chart(fig)

conn.close()
st.rerun()
import plotly.graph_objects as go

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=df['datetime_stamp'],
        y=df['close_price'],
        name='Close Price'
    )
)

fig.add_trace(
    go.Scatter(
        x=df['datetime_stamp'],
        y=df['MA20'],
        name='MA20'
    )
)

fig.add_trace(
    go.Scatter(
        x=df['datetime_stamp'],
        y=df['MA50'],
        name='MA50'
    )
)

st.plotly_chart(fig)
df['Signal'] = "Hold"

df.loc[df['MA20'] > df['MA50'], 'Signal'] = "Buy"

df.loc[df['MA20'] < df['MA50'], 'Signal'] = "Sell"

st.dataframe(
    df[['datetime_stamp','close_price','MA20','MA50','Signal']].tail(20)
)
import plotly.graph_objects as go

fig = go.Figure(data=[go.Candlestick(
    x=df['datetime_stamp'],
    open=df['open_price'],
    high=df['high_price'],
    low=df['low_price'],
    close=df['close_price']
)])

fig.update_layout(
    title="Stock Candlestick Chart",
    xaxis_title="Time",
    yaxis_title="Price"
)

st.plotly_chart(fig, use_container_width=True)
st.sidebar.header("Filters")

selected_days = st.sidebar.slider(
    "Show Last N Rows",
    50,
    len(df),
    500
)

df = df.tail(selected_days)