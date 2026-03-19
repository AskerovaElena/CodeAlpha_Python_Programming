import csv


stock_prices = {
    "AAPL": 188,
    "TSLA": 250,
    "GOOGL": 2800,
    "AMZN": 3500,
    "MSFT": 300
}

portfolio = [] 
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' when you finish adding stocks.\n")

while True:
    stock_name = input("Enter stock symbol: ").upper()
    if stock_name == "DONE":
        break
    if stock_name in stock_prices:
        while True:
            try:
                quantity = int(input(f"Enter quantity of {stock_name}: "))
                if quantity <= 0:
                    print("Quantity must be positive!")
                    continue
                break
            except ValueError:
                print("Please enter a valid number.")
        price = stock_prices[stock_name]
        total = price * quantity
        portfolio.append((stock_name, quantity, price, total))
        total_investment += total
        print(f"Added {quantity} shares of {stock_name} (Total: {total})\n")
    else:
        print("Stock not found! Please enter a valid symbol.\n")


print("\n==============================")
print(f"Total investment value: {total_investment}")
print("==============================\n")


with open("investment.txt", "w") as f:
    f.write("Stock Portfolio Tracker Results\n")
    f.write("===============================\n")
    for stock_name, quantity, price, total in portfolio:
        f.write(f"{stock_name}: Quantity={quantity}, Price={price}, Total={total}\n")
    f.write(f"\nTotal investment value: {total_investment}\n")


with open("investment.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Stock", "Quantity", "Price", "Total"])
    for stock_name, quantity, price, total in portfolio:
        writer.writerow([stock_name, quantity, price, total])
    writer.writerow(["TOTAL", "", "", total_investment])
