# 📚 Complete Code Explanation - Trade Trial Bot

This document explains **every line of code** in your trading bot project so you understand exactly what happens when the code runs.

---

## 🎯 Overview

This is an **automated trading bot** that:
1. **Fetches historical data** from the last 3 days of Nifty 50
2. **Monitors live market prices** using Alice Blue API
3. **Makes trading decisions** based on breakout & trend-following strategies
4. **Executes paper trades** (simulated trades) without real money

---

## 📁 File: `config.py`

This file stores all the **configuration settings** for the bot.

```python
# Line 1: Comment explaining this section
# Credentials

# Line 2-4: Telegram API credentials (NOT USED in current version)
TELEGRAM_API_ID = 'YOUR_API_ID' 
TELEGRAM_API_HASH = 'YOUR_API_HASH'
TELEGRAM_PHONE = 'YOUR_PHONE_NUMBER' 

# Line 7: Which Telegram channel to listen to (NOT USED)
TARGET_CHANNEL = 'me' # Defaults to Saved Messages for testing

# Line 9-11: Alice Blue broker credentials (REQUIRED for live prices)
ALICE_USERNAME = '1821138' # Your Alice Blue user ID
ALICE_API_KEY = 'TvtOZHpJdkfYTLlGhB9K6cLmdi4poLZHk2EuvufllPluGvmBq7HsAm9mcvoL6Rgej0TWEO4gKuhRShRSraRdgqhe5ZpaVx0Md6kO9pSYXp4E30fd14hagC0HGUdudAAt'

# Line 14: How many shares/lots to trade per signal
DEFAULT_QUANTITY = 50  

# Line 15: How many points below entry to set stop loss
STOP_LOSS_BUFFER = 10  

# Line 16: How many points above entry to set target
TARGET_BUFFER = 20     

# Line 19: File where trades are saved
TRADES_FILE = "trades.json"
```

**What it does:**
- Stores your broker credentials
- Defines trading parameters (quantity, stop loss, target)
- Specifies where to save trade records

---

## 📁 File: `check_pya3.py` (Currently Open in Your Editor)

This is a **debugging/testing file** to check what methods are available in the Alice Blue API.

```python
# Line 1: Import the Aliceblue class from pya3 library
from pya3 import Aliceblue

# Line 2: Import our config file (contains credentials)
import config

# Line 3: Import logging module to show messages
import logging

# Line 5: Set up logging to show INFO level messages
logging.basicConfig(level=logging.INFO)

# Line 7: Define a function called check_methods
def check_methods():
    # Line 8: Start a try block to catch errors
    try:
        # Line 9: Create an Alice Blue connection using credentials from config
        alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
        
        # Line 10: Print a header
        print("Methods in Aliceblue object:")
        
        # Line 11: Loop through all attributes of the alice object
        for item in dir(alice):
            # Line 12: Skip private methods (those starting with _)
            if not item.startswith("_"):
                # Line 13: Get the actual method/attribute object
                method = getattr(alice, item)
                # Line 14: Print the name and type (function, property, etc.)
                print(f"{item} - {type(method)}")
    
    # Line 15-16: If any error occurs, print it
    except Exception as e:
        print(f"Error: {e}")

# Line 18-19: If this file is run directly (not imported), run check_methods()
if __name__ == "__main__":
    check_methods()
```

**What it does:**
- Connects to Alice Blue API
- Lists all available functions/methods you can use
- Helps you discover API capabilities

---

## 📁 File: `main.py`

This is the **entry point** - the file you run to start the bot.

```python
# Line 1: Import asyncio (not currently used but may be needed later)
import asyncio

# Line 2: Import logging to show messages
import logging

# Line 3: Import the StrategyBot class (the main bot)
from strategy_bot import StrategyBot 

# Line 4: Import configuration settings
import config

# Line 6: Check if this file is being run directly (not imported)
if __name__ == "__main__":
    # Line 7: Print a welcome header
    print("=== Nifty 50 Historical Strategy Bot ===")
    
    # Line 8: Tell user how to stop the bot
    print("Press Ctrl+C to stop.")
    
    # Line 11-12: Check if user configured their Alice Blue credentials
    if config.ALICE_USERNAME == 'YOUR_USER_ID':
         print("WARNING: Live Data not configured! Paper trading will use signal price.")

    # Line 14: Start a try block to catch errors
    try:
        # Line 15: Create a new StrategyBot instance
        bot = StrategyBot()
        
        # Line 16: Run the bot (starts the main loop)
        bot.run() # This runs the loop
    
    # Line 17-18: If user presses Ctrl+C, stop gracefully
    except KeyboardInterrupt:
        print("\nBot Stopped.")
    
    # Line 19-20: If any other error occurs, show it
    except Exception as e:
        print(f"Error: {e}")
```

**What it does:**
- Displays startup messages
- Creates and runs the trading bot
- Handles graceful shutdown on Ctrl+C

---

## 📁 File: `data_fetcher.py`

This file **fetches historical Nifty 50 data** from Yahoo Finance.

```python
# Line 1: Import yfinance (Yahoo Finance library) to get stock data
import yfinance as yf

# Line 2: Import pandas for data manipulation
import pandas as pd

# Line 3: Import logging to show messages
import logging

# Line 4: Import datetime modules for date handling
from datetime import datetime, timedelta

# Line 6: Create a logger for this file
logger = logging.getLogger(__name__)

# Line 8: Define the DataFetcher class
class DataFetcher:
    # Line 9-10: Constructor - initializes with ticker symbol (default: ^NSEI = Nifty 50)
    def __init__(self, ticker="^NSEI"):
        self.ticker = ticker  # Store ticker symbol
        self.data = None      # Will store raw data
        self.stats = {}       # Will store calculated statistics

    # Line 14: Define method to fetch last 3 days of data
    def fetch_last_3_days(self):
        """
        Fetches the last 5 days (safe buffer) of OHLC data from Yahoo Finance.
        Calculates the required metrics for the last 3 *completed* trading sessions.
        """
        # Line 19: Start try block to catch errors
        try:
            # Line 21: Download data from Yahoo Finance
            # period='5d' = last 5 days (buffer for weekends/holidays)
            # interval='1d' = daily candles
            # progress=False = don't show download progress bar
            df = yf.download(self.ticker, period="5d", interval="1d", progress=False)
            
            # Line 23-25: Check if we got enough data
            if df.empty or len(df) < 3:
                logger.error("Not enough historical data from yfinance.")
                return None

            # Line 36: Get the date of the last row in data
            last_date = df.index[-1].date()
            
            # Line 37: Get today's date
            today = datetime.now().date()
            
            # Line 39-41: If last row is today (incomplete candle), exclude it
            if last_date >= today:
                # Exclude incomplete today candle for reference calculation
                df = df.iloc[:-1]  # Remove last row
            
            # Line 43-45: Check again if we have enough data
            if len(df) < 3:
                logger.error("Not enough completed historical data.")
                return None
            
            # Line 47: Get the last 3 completed days
            last_3_days = df.iloc[-3:]
            
            # Line 51: Check if columns are MultiIndex (yfinance format issue)
            if isinstance(last_3_days.columns, pd.MultiIndex):
                # Line 53: Get maximum High from 3 days
                highs = last_3_days['High'].max().item() # .item() converts to float
                
                # Line 54: Get minimum Low from 3 days
                lows = last_3_days['Low'].min().item()
                
                # Line 57: Check if ALL 3 days are green (Close > Open)
                green_days = (last_3_days['Close'] > last_3_days['Open']).all().item()
            else:
                # Line 59-61: Same logic for non-MultiIndex columns
                highs = last_3_days['High'].max()
                lows = last_3_days['Low'].min()
                green_days = (last_3_days['Close'] > last_3_days['Open']).all()

            # Line 63-68: Store calculated statistics
            self.stats = {
                '3_day_high': float(highs),      # Highest point in 3 days
                '3_day_low': float(lows),        # Lowest point in 3 days
                '3_day_uptrend': bool(green_days),  # True if all 3 days green
                'last_close': float(last_3_days['Close'].iloc[-1].item())  # Yesterday's close
            }
            
            # Line 70: Log the calculated stats
            logger.info(f"Historical Data Stats: {self.stats}")
            
            # Line 71: Return the stats dictionary
            return self.stats

        # Line 73-75: If any error occurs, log it and return None
        except Exception as e:
            logger.error(f"Error fetching historical data: {e}")
            return None

# Line 77-79: If this file is run directly, test the fetcher
if __name__ == "__main__":
    fetcher = DataFetcher()
    print(fetcher.fetch_last_3_days())
```

**What it does:**
- Downloads last 3 days of Nifty 50 data from Yahoo Finance
- Calculates:
  - 3-day high
  - 3-day low
  - Whether all 3 days were bullish (green)
  - Last closing price

---

## 📁 File: `live_feed.py`

This file **connects to Alice Blue** to get real-time market prices.

```python
# Line 1: Import logging module
import logging

# Line 2: Import config file with credentials
import config

# Line 3: Import datetime for time operations
import datetime

# Line 6-11: Fix for a bug in pya3 library
try:
    import pya3.alicebluepy
    import datetime
    pya3.alicebluepy.time = datetime.time  # Replace broken time module
except ImportError:
    pass  # If import fails, skip the fix

# Line 13: Import Aliceblue class
from pya3 import Aliceblue

# Line 15: Create logger for this file
logger = logging.getLogger(__name__)

# Line 17: Define LiveFeed class
class LiveFeed:
    # Line 18: Constructor
    def __init__(self):
        self.alice = None         # Will store Alice Blue connection
        self.session_id = None    # Will store session ID
        self.connected = False    # Connection status flag
        self.connect()            # Call connect method

    # Line 24: Method to establish connection
    def connect(self):
        # Line 25: Start try block
        try:
            # Line 26: Create Alice Blue connection
            self.alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
            
            # Line 27: Get session ID (required for API calls)
            self.session_id = self.alice.get_session_id()['sessionID']
            
            # Line 28: Mark as connected
            self.connected = True
            
            # Line 29: Log success
            logger.info("Connected to Alice Blue Live Feed!")
        
        # Line 30-33: If connection fails
        except Exception as e:
            logger.error(f"Alice Blue Connection Failed: {e}")
            logger.warning("Bot will run, but Price Checks will fail.")
            self.connected = False

    # Line 35: Method to get Last Traded Price (LTP)
    def get_ltp(self, symbol, exchange='NSE'):
        """
        Fetches Last Traded Price. 
        """
        # Line 39-40: If not connected, return None
        if not self.connected:
            return None
        
        # Line 42: Start try block
        try:
            # Line 44: Store symbol for processing
            target_symbol = symbol
            
            # Line 45-46: Handle Nifty 50 index name variations
            if symbol.upper() in ['NIFTY 50', 'NIFTY', '^NSEI']:
                target_symbol = 'Nifty 50'  # Standardize to Alice Blue format
            
            # Line 47-48: Handle Bank Nifty name variations
            elif symbol.upper() in ['BANK NIFTY', 'BANKNIFTY', 'NIFTY BANK']:
                target_symbol = 'Nifty Bank'

            # Line 51: Log what we're fetching
            logger.debug(f"Fetching instrument for {target_symbol}")
            
            # Line 52: Get instrument object from Alice Blue
            ins = self.alice.get_instrument_by_symbol('NSE', target_symbol)
            
            # Line 54: If instrument found
            if ins:
                # Line 55: Log fetching quote
                logger.debug(f"Fetching quote for {target_symbol}")
                
                # Line 56: Get price quote for the instrument
                quote = self.alice.get_scrip_info(ins)
                
                # Line 58: If quote exists and is a dictionary
                if quote and isinstance(quote, dict):
                    # Line 60-62: Check different possible keys for LTP
                    for key in ['Ltp', 'ltp', 'LTP']:
                        if key in quote:
                            return float(quote[key])  # Return LTP as float
                
                # Line 63-64: If quote is an object with Ltp attribute
                elif hasattr(quote, 'Ltp'):
                    return float(quote.Ltp)
            
            # Line 66: If nothing worked, return None
            return None

        # Line 68-72: If any error occurs
        except Exception as e:
            logger.error(f"Error fetching LTP for {symbol}: {e}")
            import traceback
            logger.error(traceback.format_exc())  # Print full error trace
            return None

    # Line 74-76: Placeholder method for future use
    def search_token(self, name):
        # Implementation to find the correct symbol token from a text string
        pass
```

**What it does:**
- Connects to Alice Blue broker API
- Gets real-time Last Traded Price (LTP) for stocks/indices
- Handles different name formats for Nifty indices

---

## 📁 File: `paper_trader.py`

This file **simulates trading** without using real money.

```python
# Line 1: Import json to save/load trades
import json

# Line 2: Import os to check if files exist
import os

# Line 3: Import datetime to timestamp trades
import datetime

# Line 5: Define PaperTrader class
class PaperTrader:
    # Line 6: Constructor
    def __init__(self, filename="trades.json", live_feed=None):
        self.filename = filename      # File to save trades
        self.live_feed = live_feed    # LiveFeed object for prices
        self.portfolio = {}           # Currently open positions
        self.history = []             # Closed trades history
        self.load_portfolio()         # Load existing trades

    # Line 14: Method to load portfolio from file
    def load_portfolio(self):
        # Line 15: If file exists
        if os.path.exists(self.filename):
            # Line 16: Try to read it
            try:
                # Line 17: Open file for reading
                with open(self.filename, 'r') as f:
                    # Line 18: Parse JSON
                    data = json.load(f)
                    # Line 19: Load portfolio (open positions)
                    self.portfolio = data.get('portfolio', {})
                    # Line 20: Load history (closed trades)
                    self.history = data.get('history', [])
            
            # Line 21-23: If file is corrupted, start fresh
            except json.JSONDecodeError:
                self.portfolio = {}
                self.history = []

    # Line 25: Method to save portfolio to file
    def save_portfolio(self):
        # Line 26-29: Create data structure
        data = {
            'portfolio': self.portfolio,
            'history': self.history
        }
        # Line 30-31: Write to file as JSON
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)  # indent=4 makes it readable

    # Line 33: Method to execute a trade
    def execute_trade(self, symbol, quantity, action, signal_price=0):
        """
        Executes a trade. Tries to get Live Price, falls back to Signal Price.
        """
        # Line 37: Get current timestamp
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Line 40: Start with signal price
        fill_price = signal_price
        
        # Line 41-44: Try to get live price
        if self.live_feed and self.live_feed.connected:
            ltp = self.live_feed.get_ltp(symbol)
            if ltp:
                fill_price = ltp  # Use live price if available
        
        # Line 47-48: If no price available, can't trade
        if fill_price == 0:
            return f"Error: Could not determine price for {symbol}"

        # Line 51-57: Check if we already have a position
        if symbol in self.portfolio:
            current_pos = self.portfolio[symbol]
            # If opposite action (BUY vs SELL), close position
            if current_pos['action'] != action:
                return self.close_position(symbol, fill_price)
            else:
                # Already have same position
                return f"Already have position in {symbol}"

        # Line 60-66: Open new position
        self.portfolio[symbol] = {
            'entry_time': timestamp,
            'entry_price': fill_price,
            'quantity': quantity,
            'action': action,
            'status': 'OPEN'
        }
        
        # Line 67: Save to file
        self.save_portfolio()
        
        # Line 68: Return confirmation message
        return f"FILLED: {action} {quantity} {symbol} @ {fill_price} (Live: {self.live_feed.connected if self.live_feed else 'No'})"

    # Line 70: Method to close a position
    def close_position(self, symbol, price=0):
        # Line 71-72: Check if position exists
        if symbol not in self.portfolio:
            return "No position to close."
        
        # Line 75-78: Try to get live price if not provided
        if price == 0 and self.live_feed and self.live_feed.connected:
            ltp = self.live_feed.get_ltp(symbol)
            if ltp:
                price = ltp

        # Line 80: Remove position from portfolio and store it
        pos = self.portfolio.pop(symbol)
        
        # Line 81: Get current timestamp
        exit_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Line 84-87: Calculate Profit & Loss
        if pos['action'] == 'BUY':
            # For BUY positions: profit = (exit - entry) * quantity
            pnl = (price - pos['entry_price']) * pos['quantity']
        else:
            # For SELL positions: profit = (entry - exit) * quantity
            pnl = (pos['entry_price'] - price) * pos['quantity']
        
        # Line 89-98: Create trade record
        trade_record = {
            'symbol': symbol,
            'entry_time': pos['entry_time'],
            'exit_time': exit_time,
            'entry_price': pos['entry_price'],
            'exit_price': price,
            'quantity': pos['quantity'],
            'pnl': pnl,
            'action': pos['action']
        }
        
        # Line 100: Add to history
        self.history.append(trade_record)
        
        # Line 101: Save to file
        self.save_portfolio()
        
        # Line 102: Return confirmation
        return f"CLOSED {symbol} @ {price}. P&L: {pnl:.2f}"

    # Line 104: Method to get trading summary
    def get_summary(self):
        # Line 105: Calculate total P&L
        total_pnl = sum([t['pnl'] for t in self.history])
        
        # Line 106: Count open positions
        open_positions = len(self.portfolio)
        
        # Line 107-110: Return formatted summary
        return (f"=== Paper Trading Summary ===\n"
                f"Total Realized P&L: {total_pnl:.2f}\n"
                f"Open Positions: {open_positions}\n"
                f"Trade Count: {len(self.history)}")

# Line 112-116: If file run directly, test the paper trader
if __name__ == "__main__":
    trader = PaperTrader()
    print(trader.execute_trade("NIFTY 19500 CE", 50, action="BUY", signal_price=100))
    print(trader.close_position("NIFTY 19500 CE", 120))
    print(trader.get_summary())
```

**What it does:**
- Simulates buying and selling without real money
- Tracks open positions
- Calculates profit/loss for each trade
- Saves all trades to `trades.json`

---

## 📁 File: `strategy_bot.py` (THE MAIN BRAIN 🧠)

This is the **main trading strategy** that makes all the decisions.

```python
# Line 1: Import logging
import logging

# Line 2: Import PaperTrader class
from paper_trader import PaperTrader

# Line 3: Import LiveFeed class
from live_feed import LiveFeed

# Line 4: Import DataFetcher class
from data_fetcher import DataFetcher

# Line 5: Import config
import config

# Line 6: Import time module for delays
import time

# Line 7: Import sys (not currently used)
import sys

# Line 8: Import datetime
import datetime

# Line 11-15: Fix for pya3 library bug
try:
    import pya3.alicebluepy
    pya3.alicebluepy.time = datetime.time
except ImportError:
    pass

# Line 18: Setup logging format
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)

# Line 19: Create logger
logger = logging.getLogger(__name__)

# Line 21: Define StrategyBot class
class StrategyBot:
    # Line 22: Constructor
    def __init__(self):
        # Line 23: Create LiveFeed instance
        self.live_feed = LiveFeed()
        
        # Line 24: Create PaperTrader instance
        self.trader = PaperTrader(config.TRADES_FILE, live_feed=self.live_feed)
        
        # Line 25: Create DataFetcher instance for Nifty 50
        self.fetcher = DataFetcher(ticker="^NSEI") # Nifty 50
        
        # Line 26: Initialize data stats
        self.data_stats = None
        
        # Line 27: Bot running flag
        self.running = True
        
        # Line 28: Track last trade time (for cooldown)
        self.last_trade_time = 0

    # Line 30: Main run method
    def run(self):
        # Line 31-32: Print startup messages
        print("=== Nifty 3-Day Strategy Bot ===")
        print("Initializing... Fetching Historical Data...")
        
        # Line 35: Fetch 3-day historical data ONCE at startup
        self.data_stats = self.fetcher.fetch_last_3_days()
        
        # Line 36-38: If data fetch failed, exit
        if not self.data_stats:
            logger.error("Failed to get historical data. Exiting.")
            return

        # Line 40-41: Print stats and start monitoring
        print(f"Stats Loaded: {self.data_stats}")
        print("Monitoring Live Market... (Ctrl+C to stop)")

        # Line 43-44: Main loop
        try:
            while self.running:
                # Line 46: Get live price of Nifty 50
                ltp = self.live_feed.get_ltp("NIFTY 50", exchange="NSE") 
                
                # Line 55-59: If price not available, wait and retry
                if not ltp:
                    # Mock price for testing if live feed fails or market closed
                    # logger.warning("Could not fetch Live LTP. Retrying in 5s...")
                    time.sleep(5)
                    continue

                # Line 61: Check if any trading signal is triggered
                self.check_strategy(ltp)
                
                # Line 62: Wait 2 seconds before next check
                time.sleep(2) # Check every 2 seconds

        # Line 64-65: If user presses Ctrl+C
        except KeyboardInterrupt:
            print("\nBot Stopped by User.")

    # Line 67: Method to check trading strategy
    def check_strategy(self, current_price):
        """
        Evaluates Strategy A (Breakout) OR Strategy B (Trend Follow).
        """
        # Line 71: Get historical stats
        stats = self.data_stats
        
        # Line 77-78: Initialize signal variables
        signal = None
        reason = ""

        # === STRATEGY A: BREAKOUT ===
        
        # Line 81-83: Check if price broke ABOVE 3-day high (BUY signal)
        if current_price > stats['3_day_high']:
            signal = "BUY"
            reason = f"Breakout above 3-Day High ({stats['3_day_high']})"
        
        # Line 86-88: Check if price broke BELOW 3-day low (SELL signal)
        elif current_price < stats['3_day_low']:
            signal = "SELL"
            reason = f"Breakout below 3-Day Low ({stats['3_day_low']})"

        # === STRATEGY B: TREND FOLLOWING ===
        
        # Line 92-98: If uptrend and price above previous close
        elif stats['3_day_uptrend'] and current_price > stats['last_close']:
            # Avoid conflict: If it's not a breakout yet but decent trend
            # Maybe add entry? For now, let's prioritize Breakout as it's stronger.
            # Or we can treat this as a secondary buy signal.
            if not signal: # Only if not already signaled
                signal = "BUY"
                reason = "3-Day Uptrend & Above Previous Close"

        # Line 100: If any signal was triggered
        if signal:
            # Line 102-104: Check cooldown period (5 minutes)
            now = time.time()
            if now - self.last_trade_time < 300: # 5 Minutes cooldown
                 return  # Exit without trading

            # Line 106: Log signal
            logger.info(f"SIGNAL TRIGGERED: {signal} @ {current_price} | Reason: {reason}")
            
            # Line 109-110: Calculate strike price (round to nearest 100)
            # Example: If Nifty at 19523, strike = 19500
            strike = round(current_price / 100) * 100
            
            # Line 111-114: Choose instrument based on signal
            if signal == "BUY":
                # For BUY signal, buy Call Option
                instrument = f"NIFTY {strike} CE"
            else:
                # For SELL signal, buy Put Option
                instrument = f"NIFTY {strike} PE" # If signal is SELL (Short Market), we BUY PE
            
            # Line 116: Debug message
            print(f"DEBUG: Placing Order for {instrument}")
            
            # Line 119: Execute trade via PaperTrader
            res = self.trader.execute_trade(instrument, config.DEFAULT_QUANTITY, "BUY", signal_price=current_price)
            
            # Line 121: Log execution result
            logger.info(f"Execution: {res}")
            
            # Line 122: Update last trade time
            self.last_trade_time = now
            
            # Line 126: Sleep 10 seconds to avoid duplicate orders
            time.sleep(10) 

# Line 128-130: If file run directly, create and run bot
if __name__ == "__main__":
    bot = StrategyBot()
    bot.run()
```

**What it does - THE COMPLETE STRATEGY:**

1. **Fetches 3-day historical data** (high, low, trend)
2. **Every 2 seconds**, checks live Nifty 50 price
3. **Triggers signals** based on:
   - **Strategy A (Breakout)**: 
     - BUY if price > 3-day high
     - SELL if price < 3-day low
   - **Strategy B (Trend Following)**:
     - BUY if 3-day uptrend AND price > yesterday's close
4. **Executes trades** by buying Call/Put options
5. **Has 5-minute cooldown** to avoid spam

---

## 🔄 How It All Works Together

```
main.py (STARTS HERE)
   ↓
Creates StrategyBot
   ↓
StrategyBot.__init__ creates:
   ├── LiveFeed (connects to Alice Blue)
   ├── PaperTrader (manages trades)
   └── DataFetcher (gets historical data)
   ↓
StrategyBot.run():
   ├── Fetches 3-day data once
   ├── Starts infinite loop
   │   ├── Gets live Nifty price
   │   ├── Checks strategy conditions
   │   ├── If signal → executes trade
   │   └── Waits 2 seconds
   └── Repeats until Ctrl+C
```

---

## 📊 Example Scenario

**Situation:**
- 3-day high: 19,500
- 3-day low: 19,200
- Current live price: 19,550

**What happens:**
1. Bot sees: `19,550 > 19,500` (3-day high)
2. **BREAKOUT SIGNAL TRIGGERED!** ✅
3. Bot calculates strike: `round(19550/100)*100 = 19,600`
4. Bot creates instrument: `"NIFTY 19600 CE"`
5. Bot executes: `BUY 50 qty of NIFTY 19600 CE @ 19,550`
6. Trade saved to `trades.json`
7. Bot waits 5 minutes before next trade
8. Continues monitoring...

---

## 🎓 Key Concepts Explained

### What is Paper Trading?
- **Simulated trading** with fake money
- Tests strategy without financial risk
- Tracks real prices but doesn't execute real orders

### What are CE and PE?
- **CE (Call European)**: Option that profits when price goes UP
- **PE (Put European)**: Option that profits when price goes DOWN

### What is a Breakout Strategy?
- When price breaks above resistance (3-day high) → BUY
- When price breaks below support (3-day low) → SELL

### What is Cooldown?
- Prevents bot from placing multiple trades too quickly
- Set to 5 minutes (300 seconds)

---

## ⚠️ Important Notes

1. **Alice Blue credentials are REQUIRED** for live prices
2. **Market must be open** to get real prices
3. **Paper trading only** - no real money involved
4. **Cooldown prevents spam** - one trade per 5 minutes
5. **Data updates once** at bot startup (not continuously)

---

## 🚀 To Run the Bot

```bash
python main.py
```

Press `Ctrl+C` to stop.

---

**Hope this helps you understand every single line! 🎉**
