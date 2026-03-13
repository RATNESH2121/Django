import re

class SignalParser:
    def __init__(self):
        # Regex patterns to extract trade details
        # Covers variations: "BUY NIFTY", "LONG BANKNIFTY", etc.
        self.patterns = {
            'buy': re.compile(r'(?i)(BUY|LONG)\s+(NIFTY|BANKNIFTY)?.*?(CE|PE)?'),
            'sell': re.compile(r'(?i)(SELL|SHORT)\s+(NIFTY|BANKNIFTY)?.*?(CE|PE)?'),
            'price': re.compile(r'(?i)(ABOVE|AT|CMP|BETWEEN)\s*([\d\.]+)'),
            'sl': re.compile(r'(?i)(SL|STOP LOSS)\s*([\d\.]+)'),
            'target': re.compile(r'(?i)(TARGET|TGT|T1)\s*([\d\.]+)')
        }

    def parse_message(self, text):
        """
        Parses a Telegram message string and returns a dictionary of trade details.
        """
        text = text.upper().replace('\n', ' ')
        
        signal = {
            'action': None,
            'symbol': None,
            'strike_type': None, # CE or PE
            'entry_price': None,
            'stop_loss': None,
            'target': None,
            'raw_text': text
        }

        # 1. Detect Action (BUY/SELL)
        if self.patterns['buy'].search(text):
            signal['action'] = 'BUY'
        elif self.patterns['sell'].search(text):
            signal['action'] = 'SELL'
        else:
            return None # Not a trade signal

        # 2. Detect Symbol (NIFTY/BANKNIFTY)
        if 'BANKNIFTY' in text or 'BANK NIFTY' in text:
            signal['symbol'] = 'BANKNIFTY'
        elif 'NIFTY' in text:
            signal['symbol'] = 'NIFTY'
        elif 'FINNIFTY' in text:
            signal['symbol'] = 'FINNIFTY'
        
        # 3. Detect Strike Price and Type (e.g., 19500 CE)
        # Look for pattern: Number followed optionally by CE/PE
        # Or CE/PE preceded by number
        strike_match = re.search(r'(\d{5}|\d{4})\s*(CE|PE)?', text)
        strike_price = ""
        
        if strike_match:
            strike_price = strike_match.group(1)
            # If the regex caught CE/PE, well and good, otherwise check globally
            if strike_match.group(2):
                signal['strike_type'] = strike_match.group(2)

        # Fallback for CE/PE if not caught in strike regex
        if not signal.get('strike_type'):
            if 'CE' in text:
                signal['strike_type'] = 'CE'
            elif 'PE' in text:
                signal['strike_type'] = 'PE'

        # Store the full instrument name if possible
        if strike_price:
            signal['strike_price'] = strike_price
            # Update symbol to be more specific, e.g. "NIFTY 19500"
            # But the main loop constructs it as "NIFTY 19500 CE" 
            # so we just pass the raw components.
            pass
        
        # 4. Extract Numbers for Price, SL, Target
        # Entry Price
        price_match = self.patterns['price'].search(text)
        if price_match:
            signal['entry_price'] = float(price_match.group(2))
        
        # Stop Loss
        sl_match = self.patterns['sl'].search(text)
        if sl_match:
            signal['stop_loss'] = float(sl_match.group(2))

        # Target (Find all targets, take the first one for now)
        target_matches = self.patterns['target'].findall(text)
        if target_matches:
            # target_matches will be list of tuples like [('TGT', '100'), ('TARGET', '120')]
            # We want the number valid
            try:
                signal['target'] = float(target_matches[0][1])
            except (IndexError, ValueError):
                pass

        # Validation: If we have Action and Symbol, we consider it a valid signal guess
        if signal['action'] and signal['symbol']:
            return signal
        
        return None

# Test logic
if __name__ == "__main__":
    parser = SignalParser()
    test_msg = "Buy Nifty 19500 CE above 120 SL 100 Target 150"
    print(parser.parse_message(test_msg))
