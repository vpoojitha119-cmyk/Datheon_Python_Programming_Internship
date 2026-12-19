
import yfinance as yf
import csv

portfolio = {}
stock_symbols = []

# Read stock symbols from CSV
with open("constituents.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        stock_symbols.append(row["Symbol"])

print("Total stocks available:", len(stock_symbols))

# Enter stock details
while True:
    symbol = input("Enter stock symbol (or 'done' to finish): ").upper()

    if symbol == "DONE":
        break

    if symbol not in stock_symbols:
        print("Invalid stock symbol. Try again.")
        continue

    # Validate purchase price
    while True:
        try:
            buy_price = float(input("Enter purchase price: "))

            if buy_price <= 0:
                print("Purchase price must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    # Validate quantity
    while True:
        try:
            quantity = int(input("Enter number of shares: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    portfolio[symbol] = {
        "buy_price": buy_price,
        "quantity": quantity
    }

    print("Stock added successfully!")

# Calculate portfolio performance
print("\n----- STOCK PORTFOLIO SUMMARY -----")

total_investment = 0
total_market_value = 0
stock_results = []

for symbol, details in portfolio.items():
    try:
        stock = yf.Ticker(symbol)
        current_price = stock.fast_info.last_price

        if current_price is None or current_price <= 0:
            print("Unable to get price for", symbol)
            continue

    except Exception:
        print("Error fetching price for", symbol)
        continue

    buy_price = details["buy_price"]
    quantity = details["quantity"]

    investment = buy_price * quantity
    market_value = current_price * quantity

    profit_loss = market_value - investment
    percentage = (profit_loss / investment) * 100

    total_investment += investment
    total_market_value += market_value

    stock_results.append([
        symbol,
        buy_price,
        round(current_price, 2),
        quantity,
        round(investment, 2),
        round(market_value, 2),
        round(profit_loss, 2),
        round(percentage, 2)
    ])

    print("\nStock:", symbol)
    print("Purchase Price:", buy_price)
    print("Current Price:", round(current_price, 2))
    print("Quantity:", quantity)
    print("Profit/Loss:", round(profit_loss, 2))
    print("Gain/Loss Percentage:", round(percentage, 2), "%")

# Display total portfolio value
print("\n----- TOTAL PORTFOLIO -----")

print("Total Investment:", round(total_investment, 2))
print("Total Market Value:", round(total_market_value, 2))

total_profit_loss = total_market_value - total_investment

print("Total Profit/Loss:", round(total_profit_loss, 2))

if total_investment > 0:
    total_percentage = (total_profit_loss / total_investment) * 100
    print("Total Gain/Loss Percentage:", round(total_percentage, 2), "%")

# Save results to CSV
with open("portfolio_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Stock Symbol",
        "Purchase Price",
        "Current Price",
        "Quantity",
        "Investment",
        "Market Value",
        "Profit/Loss",
        "Gain/Loss Percentage"
    ])

    writer.writerows(stock_results)

print("\nPortfolio saved to portfolio_summary.csv")
