# FAANG Financial Stocks Simulator

## 🔗<a href="https://youtu.be/RhKbDDQuNOo?si=2mU1c51gpHF5I5vq"> Video Demo </a>

<div align= "center">
<video src ="https://youtu.be/RhKbDDQuNOo?si=2mU1c51gpHF5I5vq" controls> Your browser doesn't support the video.</video>
</div>


## Description
A terminal-based program built for simulating the buying, selling, and tracking stocks from major tech companies (FAANG), which include **Meta/Facebook (META)**, **Amazon (AMZN)**, **Apple (APPL)**, **Netflix (NFLX)**, and **Alphabet/Google (GOOG)**. The program uses `yfinance` (Yahoo Finance API) to fetch real-time stock price in USD and display time in EST/EDT.

## Features
### 1. Portfolio
- Tracks portfolio using CSV files
- Displays fomatted tables using `tabulate`
- Shows the user's current hold of shares in the companies
- Displays the price and total value of the shares

#### Example Output
**Terminal**
```python
FAANG FINANCE STOCK SIMULATOR
Balance: $93903.70

1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit
Choice [1-6]: 1

Portfolio
+-----------+----------+---------+---------+
| Company   |   Shares | Price   | Total   |
+===========+==========+=========+=========+
| META      |       10 | $609.63 | $6096.3 |
+-----------+----------+---------+---------+
```

### 2. Buy Stocks
- Buy shares from the FAANG companies
- Fetches the current price of the selected company using `yfinance`

#### Example Output
**Terminal:**
```python
FAANG FINANCE STOCK SIMULATOR
Balance: $100000.00

1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit
Choice [1-6]: 2

Buy Stocks
Enter Company: META
Enter Number of Shares: 10
Price: $609.63
Total: $6096.3
Confirm? (Y/N): Y
Bought successfully!
```
`balance.csv`
```
93903.7
```

`portfolio.csv`
```
Company,Shares,Price,Total
META,10.0,$609.63,$6096.3
```
### 3. Sell Stock
- Sell owned shares from the FAANG companies
- Fetches the current price of the selected company using `yfinance`

#### Example Output
**Terminal:**
```python
FAANG FINANCE STOCK SIMULATOR
Balance: $93903.70

1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit
Choice [1-6]: 3

Sell Stocks
Enter Company: meta
Enter Number of Shares: 5
Price: $609.63
Total: $3048.15
Confirm? (Y/N): y
Sold successfully!
```
`balance.csv`
```
96951.85
```
`portfolio.csv`
```
Company,Shares,Price,Total
META,5.0,$609.63,$3048.15
```
### 4. Live Chart
- Generates stock price graphs using `matplotlib`
- Displaces a 1-month price graph with daily intervals of the selected company
- Downloads the `.png` file automatically

#### Example Output
**Terminal:**
```python
FAANG FINANCE STOCK SIMULATOR
Balance: $100000.00

1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit
Choice [1-6]: 4

Live Chart
Enter Company: META
Updating...
File saved.
```

`META_graph.png`

<img src="META_graph.png" alt = "META Graph" width = 60%>

### 5. Reset All
- Resets the user's balance
- Deletes all the data from portfolio

#### Example Output
```python
FAANG FINANCE STOCK SIMULATOR
Balance: $5716.31

1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit
Choice [1-6]: 5
Reset Amount
Enter new balance: 100000
Confirm? (Y/N): Y
Reset complete!
```
`balance.csv`
```
100000.0
```

`portfolio.csv` is empty.

### 6. Quit
- Exits the program while preserving all data
#### Example Output
```python
FAANG FINANCE STOCK SIMULATOR
Balance: $100000.00

1. View Portfolio
2. Buy Stocks
3. Sell Stocks
4. Live Chart
5. Reset All
6. Quit
Choice [1-6]: 6
Session Ended. Thank you.
```

## File Structure
- `project.py` - Main file for the program
- `test_program.py` - Unit tests
- `balance.csv` - Stores the current balance of the user
- `portfolio.csv` - Stores the company shares the user currently own

## How to Run
1. Download the necessary modules for this program — `matplotlib`, `tabulate`, `sys`, `yfinance`. Run this on the terminal.

    ``` bash
    pip install matplotlib tabulate sys yfinance
    ```
2. Run this on the terminal.

    ``` bash
    python project.py
    ```

## Design Choices
The project is intentionally kept simple to essentially focus on the core functionality such as buying, selling, and tracking stock trends from these companies. CSV files were used for data storage instead of a database to keep the program easy to run without requiring additional setup.

The scope of the project is centered on FAANG companies' stocks to reduce the potential bugs of the program. To keep its simplicity, the project is ran on a terminal-based interface. Functions were built to load and update the data in the CSV files.

## Challenges
Initially, the details from CSV files were not saving properly. I solved this by storing the data to a dictionary called `dict_portfolio` before wriiting it back to `portfolio.csv` to save all the necessary information.

I also had multiple overly complicated functions which made it challenging to create unit tests. I had to disect each function and move most of the logic code to `main()`.

Lastly, I noticed that the META graph has a large gap on each interval, so I wanted the graph's y-axis to always show in a 10 interval. I ended up with using `MultipleLocator(10)` from `matplotlib` to fix this.

## Future Improvements
- Expand more stocks beyond FAANG companies' stocks from `yfinance`
- Add profit or loss
- Support the local timezone and currency of the user
- Convert into a desktop application
