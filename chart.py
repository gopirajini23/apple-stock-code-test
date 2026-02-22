import json
import matplotlib.pyplot as plt
from datetime import datetime

# Load JSON data
with open("historicalPrices.json", "r") as f:
    data = json.load(f)

# Extract dates and closing prices
dates = [datetime.strptime(item["Date"], "%Y-%m-%d") for item in data]
closes = [float(item["Close"]) for item in data]

# Create line chart
plt.figure()
plt.plot(dates, closes)

# Required labels (as mentioned in PDF)
plt.xlabel("Date")
plt.ylabel("Close (USD)")
plt.title("Apple (AAPL) – Historical close prices (last year)")

# Improve readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save chart
plt.savefig("chart.png")

print("Chart saved as chart.png")

plt.show()