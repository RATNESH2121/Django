from pya3 import Aliceblue
import config
import logging

logging.basicConfig(level=logging.INFO)

def check_methods():
    try:
        alice = Aliceblue(user_id=config.ALICE_USERNAME, api_key=config.ALICE_API_KEY)
        print("Methods in Aliceblue object:")
        for item in dir(alice):
            if not item.startswith("_"):
                method = getattr(alice, item)
                print(f"{item} - {type(method)}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_methods()
