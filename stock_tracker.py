# stock portfolio tracker

#hardcoded stock prices
stock_prices = {
    "AAPL":180,
    "TSLA":250,
    "GOOGL":140,
    "AMZN":170,
    "MSFT":420,
}
total_investment = 0

print("Stock portfolio tracker")
print("Available stocks", ", ".join(stock_prices.keys()))

n = int(input("Enter the number of stocks you own: "))
for i in range(n):
    stock_name = input(f"\nEnter stock {i+1} name").upper()
    
    if stock_name  in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_price[stock_name] * quantity
        total_investment += investment
    else:
        print("stock not found!")

        print("\n Total investment value: $", total_investment)

        #save tne result to the text file
        with open("portfolio.txt","w") as file:
              file.write(f"Total investment value: $ {total_investment}")

         

        print("Result saved to portfolio.txt")