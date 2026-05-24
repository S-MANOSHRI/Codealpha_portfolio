stock_prices = {
    "TSLA": 250,
    "MSFT": 320,
    "GOOGLE": 140,
    "AAPL": 180,
    "AMZN": 145
}

total_value = 0
portfolio = []

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(stock,"-" ,price)
while True:
    name= input("\nEnter stock name: ").upper()
    
    if name=="DONE":
        break

    if name  in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[name] * quantity
        total_value += investment
        
        portfolio.append(f"{name} - quantity: {quantity} - investment: {investment}")
        print("Added:",investment)

    else:
         print("Stock not available!")

    print("If adding all the stocks to the portfolio is done,type DONE to finish.")
print("Total Investment value:",total_value)
save_portfolio=input("Do you want to save the result? (yes/no):").lower()

if save_portfolio=="yes":
     file=open("portfolio.txt","w")
     file.write("Stock Portfolio")
    
     file.write("\n-------------------\n")
     for i in portfolio:
          file.write(i+"\n")

     file.write("---------------------\n")
     file.write(f"Total investment value: {total_value}")

     file.close()

print("\nPortfolio saved successfully!")