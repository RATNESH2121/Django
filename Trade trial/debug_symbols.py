import logging
from live_feed import LiveFeed
import config
from pya3 import Aliceblue

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def debug_symbols():
    try:
        alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
        session = alice.get_session_id()
        print(f"Login Success. Session: {session.get('sessionID', 'Error')[:10]}...")
        
        # Try to search for Nifty keywords
        print("\nSearching for 'Nifty' in NSE instruments...")
        # Note: get_all_instruments is heavy, let's try a targeted search if possible
        # Or just try common exchange codes
        
        test_names = ['Nifty 50', 'NIFTY', 'NIFTY 50', 'Nifty Bank', 'NIFTY BANK']
        for name in test_names:
            try:
                ins = alice.get_instrument_by_symbol('NSE', name)
                if ins:
                    print(f"FOUND: '{name}' -> Token: {ins.token}")
                    quote = alice.get_scrip_info(ins)
                    print(f"QUOTE for {name}: {quote}")
            except:
                pass

        print("\nSearching in NFO (Futures) for Nifty...")
        # NFO symbols are like NIFTY25JANFUT
        try:
            # Simple futures search
            ins = alice.get_buy_sell_order_info('NFO', 'NIFTY') # Sometimes this helps find names
            print(f"NFO Info: {ins}")
        except:
            pass

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_symbols()
