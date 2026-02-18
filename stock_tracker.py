stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300
}

total_investment = 0

print("Stock Portfolio Tracker")

while True:
    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()
    
    if stock_name == "DONE":
        break
    
    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        total_investment += stocks[stock_name] * quantity
    else:
        print("Stock not available!")

print("Total Investment Value: $", total_investment)

# Optional: Save to file
with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment: ${total_investment}")

print("Portfolio saved in portfolio.txt")
