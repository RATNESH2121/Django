import json
import os
import datetime

class PaperTrader:
    def __init__(self, filename="trades.json", live_feed=None):
        self.filename = filename
        self.live_feed = live_feed # Inject Live Feed dependency
        self.portfolio = {} 
        self.history = []
        self.load_portfolio()

    # ... load/save methods same ...
    def load_portfolio(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.portfolio = data.get('portfolio', {})
                    self.history = data.get('history', [])
            except json.JSONDecodeError:
                self.portfolio = {}
                self.history = []

    def save_portfolio(self):
        data = {
            'portfolio': self.portfolio,
            'history': self.history
        }
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)

    def execute_trade(self, symbol, quantity, action, signal_price=0):
        """
        Executes a trade. Tries to get Live Price, falls back to Signal Price.
        """
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Try to get Real Price
        fill_price = signal_price
        if self.live_feed and self.live_feed.connected:
            ltp = self.live_feed.get_ltp(symbol)
            if ltp:
                fill_price = ltp
        
        # If no price (and no live feed), we can't trade comfortably
        if fill_price == 0:
            return f"Error: Could not determine price for {symbol}"

        # Logic: Close Check
        if symbol in self.portfolio:
            current_pos = self.portfolio[symbol]
            if current_pos['action'] != action:
                return self.close_position(symbol, fill_price)
            else:
                # Adding to position logic (optional)
                return f"Already have position in {symbol}"

        # Open New Position
        self.portfolio[symbol] = {
            'entry_time': timestamp,
            'entry_price': fill_price,
            'quantity': quantity,
            'action': action,
            'status': 'OPEN'
        }
        self.save_portfolio()
        return f"FILLED: {action} {quantity} {symbol} @ {fill_price} (Live: {self.live_feed.connected if self.live_feed else 'No'})"

    def close_position(self, symbol, price=0):
        if symbol not in self.portfolio:
            return "No position to close."
        
        # If price 0, fetch live
        if price == 0 and self.live_feed and self.live_feed.connected:
            ltp = self.live_feed.get_ltp(symbol)
            if ltp:
                price = ltp

        pos = self.portfolio.pop(symbol)
        exit_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # P&L
        if pos['action'] == 'BUY':
            pnl = (price - pos['entry_price']) * pos['quantity']
        else:
            pnl = (pos['entry_price'] - price) * pos['quantity']
        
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
        
        self.history.append(trade_record)
        self.save_portfolio()
        return f"CLOSED {symbol} @ {price}. P&L: {pnl:.2f}"

    def get_summary(self):
        total_pnl = sum([t['pnl'] for t in self.history])
        open_positions = len(self.portfolio)
        return (f"=== Paper Trading Summary ===\n"
                f"Total Realized P&L: {total_pnl:.2f}\n"
                f"Open Positions: {open_positions}\n"
                f"Trade Count: {len(self.history)}")

if __name__ == "__main__":
    trader = PaperTrader()
    print(trader.execute_trade("NIFTY 19500 CE", 50, action="BUY", signal_price=100))
    print(trader.close_position("NIFTY 19500 CE", 120))
    print(trader.get_summary())
