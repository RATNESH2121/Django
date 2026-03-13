import logging
from paper_trader import PaperTrader
from live_feed import LiveFeed
from data_fetcher import DataFetcher
import config
import time
import sys
import datetime

# Fix for common bug in pya3 library
try:
    import pya3.alicebluepy
    pya3.alicebluepy.time = datetime.time
except ImportError:
    pass

# Setup Logging
logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

class StrategyBot:
    def __init__(self):
        self.live_feed = LiveFeed()
        self.trader = PaperTrader(config.TRADES_FILE, live_feed=self.live_feed)
        self.fetcher = DataFetcher(ticker="^NSEI") # Nifty 50
        self.data_stats = None
        self.running = True
        self.last_trade_time = 0

    def run(self):
        print("=== Nifty 3-Day Strategy Bot ===")
        print("Initializing... Fetching Historical Data...")
        
        # 1. Get Historical Data Once (at startup)
        self.data_stats = self.fetcher.fetch_last_3_days()
        if not self.data_stats:
            logger.error("Failed to get historical data. Exiting.")
            return

        print(f"Stats Loaded: {self.data_stats}")
        print("Monitoring Live Market... (Ctrl+C to stop)")

        try:
            while self.running:
                # 2. Get Live Price
                ltp = self.live_feed.get_ltp("NIFTY 50", exchange="NSE") 
                # Note: LiveFeed needs to support getting Index Spot Price.
                # If Alice Blue Index symbol differs, we need to adjust.
                # Usually 'Nifty 50' or 'Nifty Bank' index token is needed.
                # For now, let's assume get_ltp can handle "Nifty 50" if mapped correctly,
                # OR we use the nearest Future contract for actionable price if Index not available.
                
                # Fallback implementation note:
                # If get_ltp returns None for "NIFTY 50", we might need "NIFTY JAN FUT" etc.
                if not ltp:
                    # Mock price for testing if live feed fails or market closed
                    # logger.warning("Could not fetch Live LTP. Retrying in 5s...")
                    time.sleep(5)
                    continue

                self.check_strategy(ltp)
                time.sleep(2) # Check every 2 seconds

        except KeyboardInterrupt:
            print("\nBot Stopped by User.")

    def check_strategy(self, current_price):
        """
        Evaluates Strategy A (Breakout) OR Strategy B (Trend Follow).
        """
        stats = self.data_stats
        
        # Strategy A: Breakout
        # Buy if Price > 3-Day High
        # Sell if Price < 3-Day Low (Short)
        
        signal = None
        reason = ""

        # Condition A: Breakout High
        if current_price > stats['3_day_high']:
            signal = "BUY"
            reason = f"Breakout above 3-Day High ({stats['3_day_high']})"
        
        # Condition A: Breakout Low
        elif current_price < stats['3_day_low']:
            signal = "SELL"
            reason = f"Breakout below 3-Day Low ({stats['3_day_low']})"

        # Strategy B: Trend Follow (If 3 days were Green, Buy on dip/open?)
        # Let's say if Uptrend AND Price > Previous Close (Gap Up confirmation)
        elif stats['3_day_uptrend'] and current_price > stats['last_close']:
            # Avoid conflict: If it's not a breakout yet but decent trend
            # Maybe add entry? For now, let's prioritize Breakout as it's stronger.
            # Or we can treat this as a secondary buy signal.
            if not signal: # Only if not already signaled
                signal = "BUY"
                reason = "3-Day Uptrend & Above Previous Close"

        if signal:
            # Check Cooldown
            now = time.time()
            if now - self.last_trade_time < 300: # 5 Minutes cooldown
                 return

            logger.info(f"SIGNAL TRIGGERED: {signal} @ {current_price} | Reason: {reason}")
            
            # Execute Trade
            # Determine Instrument (e.g., NIFTY 19500 CE) based on price
            strike = round(current_price / 100) * 100
            if signal == "BUY":
                instrument = f"NIFTY {strike} CE"
            else:
                instrument = f"NIFTY {strike} PE" # If signal is SELL (Short Market), we BUY PE
            
            print(f"DEBUG: Placing Order for {instrument}")
            
            # Execute via Paper Trader
            res = self.trader.execute_trade(instrument, config.DEFAULT_QUANTITY, "BUY", signal_price=current_price)
            
            logger.info(f"Execution: {res}")
            self.last_trade_time = now
            
            # Pause to avoid spamming orders on the same signal
            # Real bot needs state management (In Position / No Position)
            time.sleep(10) 

if __name__ == "__main__":
    bot = StrategyBot()
    bot.run()
