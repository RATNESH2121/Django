import logging
import config
import datetime

# Fix for common bug in pya3 library where they try to call 'time' module as a function
try:
    import pya3.alicebluepy
    import datetime
    pya3.alicebluepy.time = datetime.time
except ImportError:
    pass

from pya3 import Aliceblue

logger = logging.getLogger(__name__)

class LiveFeed:
    def __init__(self):
        self.alice = None
        self.session_id = None
        self.connected = False
        self.connect()

    def connect(self):
        try:
            self.alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
            self.session_id = self.alice.get_session_id()['sessionID']
            self.connected = True
            logger.info("Connected to Alice Blue Live Feed!")
        except Exception as e:
            logger.error(f"Alice Blue Connection Failed: {e}")
            logger.warning("Bot will run, but Price Checks will fail.")
            self.connected = False

    def get_ltp(self, symbol, exchange='NSE'):
        """
        Fetches Last Traded Price. 
        """
        if not self.connected:
            return None
        
        try:
            # Handle Indices
            target_symbol = symbol
            if symbol.upper() in ['NIFTY 50', 'NIFTY', '^NSEI']:
                target_symbol = 'Nifty 50'
            elif symbol.upper() in ['BANK NIFTY', 'BANKNIFTY', 'NIFTY BANK']:
                target_symbol = 'Nifty Bank'

            # Use get_instrument_by_symbol as it was verified in debug_symbols.py
            logger.debug(f"Fetching instrument for {target_symbol}")
            ins = self.alice.get_instrument_by_symbol('NSE', target_symbol)
            
            if ins:
                logger.debug(f"Fetching quote for {target_symbol}")
                quote = self.alice.get_scrip_info(ins)
                
                if quote and isinstance(quote, dict):
                    # Check common LTP keys
                    for key in ['Ltp', 'ltp', 'LTP']:
                        if key in quote:
                            return float(quote[key])
                elif hasattr(quote, 'Ltp'):
                    return float(quote.Ltp)
            
            return None

        except Exception as e:
            logger.error(f"Error fetching LTP for {symbol}: {e}")
            import traceback
            logger.error(traceback.format_exc())
            return None

    def search_token(self, name):
        # Implementation to find the correct symbol token from a text string
        pass
