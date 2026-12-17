stock_prices = {"APPL":180,"TSLA":250,"GOOL":160,"MSFT":300}

total_investment = 0

n=int(input("How many stocks do you want to add? "))

for i in range(n):
    stock_name=input("Enter stock name:").upper()
    quantity = int(input("Enter quantity:"))

    if stock_name in stock_prices:
        if quantity <=0:
            print("Enter valid quantity!")

        else:
            price = stock_prices[stock_name]
            investment = price * quantity
            total_investment += investment

            print("Investment:",investment)

    else:
        print("stock not available")

print("__________________________________")
print("Total investment:",total_investment)

#save result in .txt file
with open("portfolio.txt","w")as file:
    file.write("Stock portfolio Tracker\n")
    file.write(f"Total Investment: {total_investment}\n")
print("File saved successfully!")