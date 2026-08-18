stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "AMZN": 175}

print("--- Stock Portfolio Tracker ---")
print("Available Stocks:", ", ".join(stock_prices.keys()))

portfolio = {}
total_investment = 0

while True:
    stock = input(
        "\nEnter stock symbol to buy (or type 'done' to calculate total): "
    ).upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity_input = input(f"Enter quantity for {stock}: ")
        if quantity_input.isdigit():
            quantity = int(quantity_input)
            portfolio[stock] = portfolio.get(stock, 0) + quantity
            print(f"Added {quantity} shares of {stock}.")
        else:
            print("Please enter a valid number for quantity.")
    else:
        print("Stock not found in predefined list. Please choose a valid stock.")

print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_investment += value
    print(f"{stock}: {qty} shares @ ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

save_choice = input("Do you want to save the summary to a text file? (y/n): ").lower()
if save_choice == "y":
    with open("portfolio_summary.txt", "w") as file:
        file.write("--- Portfolio Summary ---\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            file.write(f"{stock}: {qty} shares @ ${stock_prices[stock]} = ${value}\n")
        file.write(f"\nTotal Investment Value: ${total_investment}\n")
    print("Summary saved to 'portfolio_summary.txt'.")