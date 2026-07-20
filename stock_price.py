stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 320,
    "AMZN": 140
}

portfolio = {}

print("===== STOCK PORTFOLIO TRACKER =====")

while True:

    stock = input("Enter Stock Name (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock not in stocks:
        print("Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    portfolio[stock] = quantity

    choice = input("Do you want to add another stock? (y/n): ").lower()

    if choice != "y":
        break

total = 0

print("\n------ Portfolio Summary ------")

for stock, quantity in portfolio.items():

    price = stocks[stock]
    investment = price * quantity
    total += investment

    print(f"{stock} : {quantity} x ${price} = ${investment}")

print("-------------------------------")
print(f"Total Investment = ${total}")

# Save into text file
with open("portfolio.txt", "w") as file:

    file.write("Stock Portfolio\n")
    file.write("-----------------\n")

    for stock, quantity in portfolio.items():

        price = stocks[stock]
        investment = price * quantity

        file.write(f"{stock} : {quantity} x {price} = {investment}\n")

    file.write(f"\nTotal Investment = {total}")

print("\nPortfolio saved successfully in portfolio.txt")