import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv("Stockexchange.csv")
print(df.head())


df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.sort_values('Date')
df = df.dropna()
print(df.info())


df['MA20'] = df['Close'].rolling(20).mean()
df['MA50'] = df['Close'].rolling(50).mean()
df['MA200'] = df['Close'].rolling(200).mean()
df['Daily_Return'] = df['Close'].pct_change()


plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Close'], label="Close Price")
plt.plot(df['Date'], df['MA20'], label="20-Day MA")
plt.plot(df['Date'], df['MA50'], label="50-Day MA")
plt.plot(df['Date'], df['MA200'], label="200-Day MA")
plt.xlabel("Date")
plt.ylabel("Price")
plt.title("Stock Closing Price with Moving Averages")
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['Daily_Return'])
plt.title("Daily Return")
plt.xlabel("Date")
plt.ylabel("Return")
plt.tight_layout()
plt.show()


plt.figure(figsize=(12,5))
plt.bar(df['Date'], df['Volume'],
        color=plt.cm.Blues(df['Volume'] / df['Volume'].max()))
plt.title("Trading Volume Over Time")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


volume_by_symbol = df.groupby('Symbol')['Volume'].sum()
plt.figure(figsize=(8,8))
plt.pie(volume_by_symbol, labels=volume_by_symbol.index, autopct='%1.1f%%')
plt.title("Volume Distribution by Stock Symbol")
plt.show()


corr = df[['Open','High','Low','Close','Volume']].corr()

plt.figure(figsize=(8,6))
plt.imshow(corr, interpolation='nearest')
plt.colorbar()
plt.xticks(range(len(corr)), corr.columns, rotation=45)
plt.yticks(range(len(corr)), corr.columns)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

best_day = df.loc[df['Daily_Return'].idxmax()]
worst_day = df.loc[df['Daily_Return'].idxmin()]
print("Best Day:\n", best_day)
print("\nWorst Day:\n", worst_day)

df.to_csv("cleaned_stock_data.csv", index=False)
print("Cleaned file saved: cleaned_stock_data.csv")

