# Stock Portfolio Performance Tracker 📈

A Python-based Stock Portfolio Performance Tracker that helps users manage their stock investments, monitor current market prices, and calculate portfolio performance.

## 🚀 Features

- Loads 503 S&P 500 stock symbols from a CSV dataset.
- Allows users to enter stock symbols, purchase prices, and share quantities.
- Validates user inputs to prevent invalid prices and quantities.
- Fetches current stock prices using Yahoo Finance.
- Calculates individual stock profit and loss.
- Calculates gain/loss percentages.
- Displays total portfolio investment and current market value.
- Exports portfolio results to a CSV report.

## 🛠️ Technologies Used

- Python
- yfinance
- CSV
- VS Code

## 📂 Project Structure

```text
Stock-Portfolio-Tracker/
│
├── portfolio.py
├── constituents.csv
├── portfolio_summary.csv
└── README.md
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd Stock-Portfolio-Tracker
```

**3. Install the required library**

```bash
py -m pip install yfinance
```

## ▶️ How to Run

Run the following command:

```bash
py portfolio.py
```

Enter the stock symbol, purchase price, and number of shares when prompted.

Type `done` to finish entering stocks and view your portfolio performance.

## 📊 Sample Input

```text
Enter stock symbol: AAPL
Enter purchase price: 180
Enter number of shares: 5

Enter stock symbol: MSFT
Enter purchase price: 400
Enter number of shares: 2

Enter stock symbol: done
```

## 📈 Sample Output

```text
----- STOCK PORTFOLIO SUMMARY -----

Stock: AAPL
Purchase Price: 180.0
Current Price: 338.65
Quantity: 5
Profit/Loss: 793.25
Gain/Loss Percentage: 88.14 %

Stock: MSFT
Purchase Price: 400.0
Current Price: 439.91
Quantity: 2
Profit/Loss: 79.82
Gain/Loss Percentage: 9.98 %

----- TOTAL PORTFOLIO -----

Total Investment: 1700.0
Total Market Value: 2573.07
Total Profit/Loss: 873.07
Total Gain/Loss Percentage: 51.36 %
```

*Note: Stock prices and sample results are illustrative of one test run. Actual prices change over time.*

## 📁 Output File

The program generates `portfolio_summary.csv`, containing:

- Stock symbol
- Purchase price
- Current price
- Quantity
- Total investment
- Market value
- Profit/Loss
- Gain/Loss percentage

## 👩‍💻 Author

**Govindu Gari Poojitha**

GitHub: https://github.com/vpoojitha119-cmyk

## 📌 Note

This project is developed for educational purposes. Live stock prices require an internet connection and depend on Yahoo Finance data availability.