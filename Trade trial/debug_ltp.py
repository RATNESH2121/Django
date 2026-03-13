from pya3 import Aliceblue
import config
import logging

logging.basicConfig(level=logging.INFO)

def debug_ltp():
    try:
        alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
        print(f"Alice Object Type: {type(alice)}")
        
        instrument = alice.get_instrument_by_token('NSE', 26000)
        print(f"Instrument Type: {type(instrument)}")
        print(f"Instrument Data: {instrument}")
        
        quote = alice.get_scrip_info(instrument)
        print(f"Quote Type: {type(quote)}")
        print(f"Quote Data: {quote}")
        
    except Exception as e:
        print(f"Error caught: {type(e).__name__} - {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_ltp()
