import asyncio
import logging
from strategy_bot import StrategyBot 
import config

if __name__ == "__main__":
    print("=== Nifty 50 Historical Strategy Bot ===")
    print("Press Ctrl+C to stop.")
    
    # Check Config (Basic)
    if config.ALICE_USERNAME == 'YOUR_USER_ID':
         print("WARNING: Live Data not configured! Paper trading will use signal price.")

    try:
        bot = StrategyBot()
        bot.run() # This runs the loop
    except KeyboardInterrupt:
        print("\nBot Stopped.")
    except Exception as e:
        print(f"Error: {e}")
