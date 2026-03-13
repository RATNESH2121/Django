from pya3 import Aliceblue
import config
import logging
import sys

def debug_step_by_step():
    try:
        alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
        print("1. Alice initialized")
        
        token_method = alice.get_instrument_by_token
        print(f"2. get_instrument_by_token is: {token_method} (Type: {type(token_method)})")
        
        ins = token_method('NSE', 26000)
        print(f"3. Instrument fetched: {ins} (Type: {type(ins)})")
        
        info_method = alice.get_scrip_info
        print(f"4. get_scrip_info is: {info_method} (Type: {type(info_method)})")
        
        quote = info_method(ins)
        print(f"5. Quote fetched: {quote} (Type: {type(quote)})")
        
    except Exception as e:
        print(f"FAILED at step. Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_step_by_step()
