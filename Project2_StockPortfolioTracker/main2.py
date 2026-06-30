global stockData
stockData={"AAPL":180,"TSLA":250,"GOOG":150,"MSFT":420,"AMZN":175,"NVDA":950}

def investmentValue(userData):
    value=0
    for stock in userData:
        value+=(stockData[stock]*userData[stock])
    return value


def main():
    userData={}
    while True: 

        stockName=input("Enter the stock name: ")
        while stockName not in stockData.keys():
            stockName=input("Invalid stock name, enter the name again: ")

        
        while True:
            try:
                stockQuantity=(input("Enter the quantity: "))
                stockQuantity=float(stockQuantity)
                if stockQuantity<0:
                    print("Stock Quantity should be positive.")
                    continue
                break
            except ValueError:
                print("Stock quantity has to be a number!")

        if stockName not in userData.keys():
            userData[stockName]=stockQuantity
        else:
            add=input("This stock has already been entered, do you wish to update the value? (yes/no): ").lower()
            if add=="yes":
                userData[stockName]=stockQuantity
        

        decision=input("Do you wish to enter more data? (yes/no): ").lower()
        if decision=="no":
            break

    value=investmentValue(userData)
    print(value)

    with open("file.txt","w") as f:
        f.write(f"Total Investment Value: {value}")





    

