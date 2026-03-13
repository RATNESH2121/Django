import yfinance as yf
import pandas as pd
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class DataFetcher:
    def __init__(self, ticker="^NSEI"):
        self.ticker = ticker
        self.data = None
        self.stats = {}

    def fetch_last_3_days(self):
        """
        Fetches the last 5 days (safe buffer) of OHLC data from Yahoo Finance.
        Calculates the required metrics for the last 3 *completed* trading sessions.
        """
        try:
            # Fetch data (period='5d' to cover weekends/holidays safely)
            df = yf.download(self.ticker, period="5d", interval="1d", progress=False)
            
            if df.empty or len(df) < 3:
                logger.error("Not enough historical data from yfinance.")
                return None

            # Get the last 3 completed sessions (excluding today if market open)
            # Logic: If today is a trading day and market is open, df might include today.
            # We want PREVIOUS 3 days for High/Low/Trend reference.
            
            # Simple assumption: Take the last 3 rows. 
            # If running live during market hours, the last row IS today.
            # So we should be careful. Let's take the last 3 COMPLETED days.
            # We check the date of the last row.
            
            last_date = df.index[-1].date()
            today = datetime.now().date()
            
            if last_date >= today:
                # Exclude incomplete today candle for reference calculation
                df = df.iloc[:-1]
            
            if len(df) < 3:
                logger.error("Not enough completed historical data.")
                return None
            
            last_3_days = df.iloc[-3:]
            
            # Calculate Metrics
            # Flatten MultiIndex columns (Fix for yfinance new version issues)
            if isinstance(last_3_days.columns, pd.MultiIndex):
                # Try to access 'High', 'Low', 'Close', 'Open' directly or flatten
                 highs = last_3_days['High'].max().item() # .item() converts numpy/series to float
                 lows = last_3_days['Low'].min().item()
                 # Trend: Check if Close > Open for all 3 days
                 # Vectorized check
                 green_days = (last_3_days['Close'] > last_3_days['Open']).all().item()
            else:
                 highs = last_3_days['High'].max()
                 lows = last_3_days['Low'].min()
                 green_days = (last_3_days['Close'] > last_3_days['Open']).all()

            self.stats = {
                '3_day_high': float(highs),
                '3_day_low': float(lows),
                '3_day_uptrend': bool(green_days),
                'last_close': float(last_3_days['Close'].iloc[-1].item())
            }
            
            logger.info(f"Historical Data Stats: {self.stats}")
            return self.stats

        except Exception as e:
            logger.error(f"Error fetching historical data: {e}")
            return None

if __name__ == "__main__":
    fetcher = DataFetcher()
    print(fetcher.fetch_last_3_days())
