import logging
from live_feed import LiveFeed
from data_fetcher import DataFetcher
import config
import datetime

# Patch
try:
    import pya3.alicebluepy
    pya3.alicebluepy.time = datetime.time
except:
    pass

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_all():
    print("--- 1. Testing Historical Data (yfinance) ---")
    fetcher = DataFetcher(ticker="^NSEI")
    stats = fetcher.fetch_last_3_days()
    if stats:
        print(f"SUCCESS: 3-Day High: {stats['3_day_high']}, Low: {stats['3_day_low']}")
    else:
        print("FAILED: Could not fetch historical data.")

    print("\n--- 2. Testing Alice Blue Connection (Live Data) ---")
    try:
        feed = LiveFeed()
        if feed.connected:
            print("SUCCESS: Alice Blue Connected!")
            # Try to get LTP for Nifty 50 Index (Token usually 26000 for NSE Index)
            # But let's try a common symbol search
            ltp = feed.get_ltp("Nifty 50", exchange="NSE")
            if ltp:
                print(f"SUCCESS: Live Nifty 50 Price: {ltp}")
            else:
                print("WARNING: Connected to Alice Blue, but couldn't fetch LTP for 'Nifty 50'. Check symbol mapping.")
        else:
            print("FAILED: Alice Blue Login Failed. Check your User ID and API Secret.")
    except Exception as e:
        print(f"ERROR during connection test: {e}")

if __name__ == "__main__":
    test_all()
