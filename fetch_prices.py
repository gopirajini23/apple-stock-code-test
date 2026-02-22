import yfinance as yf
import json
import pandas as pd

# Define stock symbol and date range
ticker = "AAPL"
start_date = "2025-02-10"
end_date = "2026-02-10"

# Fetch data
data = yf.download(ticker, start=start_date, end=end_date)

# If columns are MultiIndex, flatten them
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Reset index to make Date a column
data = data.reset_index()

# Select only Date and Close
data = data[["Date", "Close"]]

# Convert Date column to string
data["Date"] = data["Date"].astype(str)

# Convert Close to normal float (avoids numpy type issues)
data["Close"] = data["Close"].astype(float)

# Convert to list of dictionaries
historical_data = data.to_dict(orient="records")

# Save to JSON
with open("historicalPrices.json", "w") as f:
    json.dump(historical_data, f, indent=4)

print("Data saved successfully to historicalPrices.json")