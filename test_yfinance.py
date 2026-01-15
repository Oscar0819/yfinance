import yfinance as yf
import pandas as pd

def test_yfinance_basics(ticker_symbol="AAPL"):
    print(f"=== Testing yfinance for ticker: {ticker_symbol} ===")
    
    # 1. Initialize Ticker object
    ticker = yf.Ticker(ticker_symbol)
    
    # 2. Get company info
    print("\n--- Company Info ---")
    info = ticker.info
    print(f"Name: {info.get('longName')}")
    print(f"Sector: {info.get('sector')}")
    print(f"Business Summary: {info.get('longBusinessSummary')[:200]}...")
    
    # 3. Get historical market data
    print("\n--- Historical Data (Last 1 Month) ---")
    hist = ticker.history(period="1mo")
    print(hist.head())
    
    # 4. Get dividends and splits
    print("\n--- Dividends ---")
    print(ticker.dividends.tail())
    print("\n--- Splits ---")
    print(ticker.splits.tail())
    
    # 5. Get news
    print("\n--- News ---")
    news = ticker.news
    for item in news[:3]:
        print(f"- {item.get('title')}")

if __name__ == "__main__":
    try:
        test_yfinance_basics()
    except Exception as e:
        print(f"An error occurred: {e}")
