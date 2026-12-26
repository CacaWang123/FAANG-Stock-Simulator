from project import write_balance, load_balance, load_portfolio

def test_write_balance(tmp_path):
    file = tmp_path / "balance.csv"
    write_balance(1000, file)
    content = file.read_text()
    assert content == "1000"

def test_load_balance_there(tmp_path):
    file = tmp_path / "balance.csv"
    file.write_text(1000, file)
    content = load_balance(file)
    assert content == 1000

def test_load_balance_there(tmp_path):
    file = tmp_path / "balance.csv"
    content = load_balance(file)
    assert content == None

# Portfolio CSV Functions
def test_load_portfolio(tmp_path):
    file = tmp_path / "portfolio.csv"
    file.write_text("Company,Shares\nMETA,10\nAMZN,5")
    dict_portfolio = load_portfolio(file)
    assert dict_portfolio["META"] == 10.0
    assert dict_portfolio["AMZN"] == 5.0
