import yfinance as yf
import matplotlib.pyplot as plt
import csv
import tabulate

# Meta/Facebook(META), Amazon(AMZN), Apple(AAPL), Netflix(NFLX), Alphabet/Google(GOOG)
tickers = yf.Tickers("META AMZN AAPL NFLX GOOG")
FAANG = ["META", "AMZN", "AAPL", "NFLX", "GOOG"]
dict_portfolio = {}

# Main Program
def main():
# Introduction
    print("Welcome to FAANG FINANCE STOCK SIMULATOR")
    while load_balance() == None:
        try:
            balance = float(input("Enter Starting Balance: "))
            write_balance(balance)
            break
        except ValueError:
            continue
    choice(balance)

# Menu Choice
def choice(balance):
    while True:
        print(f"""\n         FAANG FINANCE STOCK SIMULATOR
                Balance: ${balance:.2f}
          1. View Portfolio
          2. Buy Stock
          3. Sell Stock
          4. Live Chart
          5. Reset All
          6. Quit""")
        while True:
            try:
                choice = int(input("Choice: "))
                while not 1 <= choice <= 6:
                    print("Invalid Input [1-6]. Try again.")
                    choice = int(input("Choice: "))
                break
            except ValueError:
                print("Invalid Input [1-6]. Try again.")
                continue
        if choice == 1:
            get_portfolio()
        elif choice == 2:
            balance= buy(balance)
            write_balance(balance)
        elif choice == 3:
            balance = sell(balance)
            write_balance(balance)
        elif choice == 4:
            chart()
        elif choice == 5:
            balance = reset()
        elif choice == 6:
            print(quit())
def get_price(new_company):
    price = tickers.tickers[new_company].info["currentPrice"]
    return price


# Feature: Portfolio
def get_portfolio():
    print("Portfolio")
    with open("portfolio.csv", newline = "") as file:
            r = csv.DictReader(file)
            print(tabulate.tabulate(r, headers="keys", tablefmt = "grid"), "\n")

# Feature: Buy
def buy(balance):
    print("\nBuy Stock")
    new_company = enter_company()
    new_shares = float(input("Enter Number of Shares: "))
    price = get_price()
    total = round(price * new_shares, 2)
    print(f"Price: {price}")
    print(f"Total: {total}")
    while True:
        confirm = input("Confirm? (Y/N): ").upper()
        if confirm == "Y":
            if balance >= total:
                balance -= total
                save_portfolio_buy(new_company, new_shares)
                print("Bought successfully!\n")
            else:
                print("Insufficient Balance.\n")
                continue
        elif confirm == "N":
            choice()
        else:
            continue
        return balance

def save_portfolio_buy(new_company, new_shares):
    dict_portfolio = load_portfolio()
    if new_company in dict_portfolio:
        dict_portfolio[new_company] += new_shares
    else:
        dict_portfolio[new_company] = new_shares

    with open("portfolio.csv", "w", newline = "") as file:
        writer = csv.DictWriter(file, fieldnames = ["Company", "Shares"])
        writer.writeheader()
        for company, shares in dict_portfolio.items():
            writer.writerow({
                "Company": company,
                "Shares": shares
            })

# Feature: Sell
def sell(balance):
    print("\nSell Stock")
    new_company = enter_company()
    new_shares = float(input("Enter Number of Shares: "))
    price = tickers.tickers[new_company].info["currentPrice"]
    total = round(price * new_shares, 2)
    print(f"Price: {price}")
    print(f"Total: {total}")
    while True:
        confirm = input("Confirm? (Y/N): ").upper()
        if confirm == "Y":
                balance = save_portfolio_sell(new_company, new_shares, balance, total)
                print("Sold successfully!\n")
        elif confirm == "N":
            continue
        else:
            continue
        return balance

def save_portfolio_sell(new_company, new_shares, balance, total):
    dict_portfolio = load_portfolio()
    if new_company in dict_portfolio:
        if 0 <= dict_portfolio[new_company] >= new_shares:
            dict_portfolio[new_company] -= new_shares
            if dict_portfolio[new_company] == 0:
                dict_portfolio.pop(new_company)
            balance += total
        else:
            print(f"Portfolio only has {dict_portfolio[new_company]} in {new_company}.")
            choice()
    with open("portfolio.csv", "w", newline = "") as file:
        writer = csv.DictWriter(file, fieldnames = ["Company", "Shares"])
        writer.writeheader()
        for company, shares in dict_portfolio.items():
            writer.writerow({
                "Company": company,
                "Shares": shares
            })
    return balance

# Feature: Live Chart
def chart():
    print("\nLive Chart")
    new_company = enter_company()
    data_day = yf.download(new_company, period = "1mo", interval = "1d", progress = False)
    plt.figure(figsize = (10, 10.5))
    plt.plot(data_day.index, data_day["Close"], marker = ".", markersize = 10)
    plt.title(f"{new_company} Stock Price", fontweight = "bold", fontsize = 25)
    plt.xlabel("Time (d)", fontweight = "bold")
    plt.ylabel("Price ($)", fontweight = "bold")
    plt.xticks(data_day.index, rotation = 90, fontsize = 10)
    plt.savefig(f"{new_company}_graph.png")
    print("Updating...")
    print("File saved.")

    choice()

# Feature: Reset
def reset():
    print("Reset Amount")
    while True:
        try:
            balance = round(float(input("Enter new balance: ")), 2)
            break
        except ValueError:
            continue
    while True:
        confirm = input("Confirm? (Y/N): ").upper()
        if confirm == "Y":
            write_balance(balance)
            with open("portfolio.csv", "w") as file, open("portfolio.csv") as reader:
                writer = csv.writer(file)
                for row in reader:
                    writer.writerow("")
            print("Reset complete!\n")
        elif confirm == "N":
            continue
        else:
            continue
        return balance

# Feature: Quit
def quit():
    return "Session Ended. Thank you."

# Helper Function
def enter_company():
    while True:
        company = input("Enter Company: ").upper()
        if company not in FAANG:
            print("Invalid ticker. Try again.")
            continue
        return company

# Balance CSV Functions
def write_balance(balance):
    with open("balance.csv", "w") as file:
        file.write(str(balance))

def load_balance():
    with open("balance.csv") as file:
        reader = csv.DictReader(file)
        try:
            next(reader)
            next(reader)
            return float(file.read())
        except StopIteration:
            return None

# Portfolio CSV Functions
def load_portfolio():
    with open("portfolio.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            company = row["Company"]
            shares = float(row["Shares"])
            dict_portfolio[company] = shares #append
        return dict_portfolio

if __name__ == "__main__":
    main()


