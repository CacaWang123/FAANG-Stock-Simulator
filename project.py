import yfinance as yf
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import csv
import sys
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
    balance = load_balance()

    while True:
        print(f"""\nFAANG FINANCE STOCK SIMULATOR
Balance: ${balance:.2f}\n
1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit""")
        while True:
            try:
                choice = int(input("Choice [1-6]: "))
                while not 1 <= choice <= 6:
                    print("Invalid Input [1-6]. Try again.")
                    choice = int(input("Choice: "))
                break
            except ValueError:
                print("Invalid Input [1-6]. Try again.")
                continue
        if choice == 1: #Feature: Portfolio
            with open("portfolio.csv", newline = "") as file:
                r = csv.DictReader(file)
                content = list(r)
                if not content:
                    print("Portfolio is currently empty.")
                else:
                    print("\nPortfolio")
                    print(tabulate.tabulate(content, headers="keys", tablefmt = "grid"))

        elif choice == 2: #Feature: Buy Stock
            print("\nBuy Stocks")
            while True:
                new_company = input("Enter Company: ").upper()
                if new_company not in FAANG:
                    print("Invalid ticker. Try again.")
                    continue
                break
            price = tickers.tickers[new_company].info["currentPrice"]
            new_shares = float(input("Enter Number of Shares: "))
            total = round(price * new_shares, 2)
            print(f"Price: ${price}")
            print(f"Total: ${total}")
            while True:
                confirm = input("Confirm? (Y/N): ").upper()
                if confirm == "Y":
                    if balance >= total:
                        balance = round(balance - total, 2)
                        write_balance(balance)
                        dict_portfolio = load_portfolio()
                        if new_company in dict_portfolio:
                            dict_portfolio[new_company] += new_shares
                        else:
                            dict_portfolio[new_company] = new_shares

                        with open("portfolio.csv", "w", newline = "") as file:
                            writer = csv.DictWriter(file, fieldnames = ["Company", "Shares", "Price", "Total"])
                            writer.writeheader()
                            for company, shares in dict_portfolio.items():
                                price = tickers.tickers[company].info["currentPrice"]
                                total = round(price * shares, 2)
                                writer.writerow({
                                    "Company": company,
                                    "Shares": shares,
                                    "Price": f"${price}",
                                    "Total": f"${total}"
                                })
                        print("Bought successfully!\n")
                        break
                    else:
                        print("Insufficient Balance.\n")
                elif confirm == "N":
                    break
                else:
                    continue
        elif choice == 3:
            print("\nSell Stocks")
            while True:
                new_company = input("Enter Company: ").upper()
                if new_company not in FAANG:
                    print("Invalid ticker. Try again.")
                    continue
                break
            new_shares = float(input("Enter Number of Shares: "))
            price = tickers.tickers[new_company].info["currentPrice"]
            total = round(price * new_shares, 2)
            print(f"Price: ${price}")
            print(f"Total: ${total}")
            while True:
                confirm = input("Confirm? (Y/N): ").upper()
                if confirm == "Y":
                    dict_portfolio = load_portfolio()
                    if new_company in dict_portfolio:
                        if 0 <= dict_portfolio[new_company] >= new_shares:
                            dict_portfolio[new_company] -= new_shares
                            if dict_portfolio[new_company] == 0:
                                dict_portfolio.pop(new_company)
                            balance += total
                            write_balance(balance)
                            print("Sold successfully!\n")
                            with open("portfolio.csv", "w", newline = "") as file:
                                writer = csv.DictWriter(file, fieldnames = ["Company", "Shares", "Price", "Total"])
                                writer.writeheader()
                                for company, shares in dict_portfolio.items():
                                    price = tickers.tickers[company].info["currentPrice"]
                                    total = round(price * shares, 2)
                                    writer.writerow({
                                        "Company": company,
                                        "Shares": shares,
                                        "Price": f"${price}",
                                        "Total": f"${total}"
                                    })
                        else:
                            print(f"Portfolio only has {dict_portfolio[new_company]} in {new_company}.")
                        break
                    else:
                        print(f"You currently don't have any shares in {new_company}.")
                        break

                elif confirm == "N":
                    break
                else:
                    continue

        elif choice == 4:
            print("\nLive Chart")
            while True:
                new_company = input("Enter Company: ").upper()
                if new_company not in FAANG:
                    print("Invalid ticker. Try again.")
                    continue
                break
            data_day = yf.download(new_company, period = "1mo", interval = "1d", progress = False)
            plt.figure(figsize = (10, 10.5))
            plt.plot(data_day.index, data_day["Close"], marker = ".", markersize = 10)
            plt.title(f"{new_company} Stock Price", fontweight = "bold", fontsize = 25)
            plt.gca().yaxis.set_major_locator(MultipleLocator(10)) # get current axis - y-axis specifically, and make it a 10 interval
            plt.xlabel("Time (d)", fontweight = "bold")
            plt.ylabel("Price ($)", fontweight = "bold")
            plt.xticks(data_day.index, rotation = 90, fontsize = 10)
            plt.grid()
            plt.savefig(f"{new_company}_graph.png")
            print("Updating...")
            print("File saved.")

        elif choice == 5:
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
                    break
                elif confirm == "N":
                    continue
                else:
                    continue
        elif choice == 6:
            sys.exit("Session Ended. Thank you.\n")

# Balance CSV Functions
def write_balance(balance, csvfile = "balance.csv"):
    with open(csvfile, "w") as file:
        file.write(str(balance))

def load_balance(csvfile = "balance.csv"):
    try:
        with open(csvfile) as file:
            content = csv.reader(file)
            for line in content:
                if not line:
                    return None
                return float(line[0])
    except FileNotFoundError:
        return None

# Portfolio CSV Functions
def load_portfolio(csvfile = "portfolio.csv"):
    with open(csvfile) as file:
        reader = csv.DictReader(file)
        for row in reader:
            company = row["Company"]
            shares = float(row["Shares"])
            dict_portfolio[company] = shares #append
        return dict_portfolio

if __name__ == "__main__":
    main()


