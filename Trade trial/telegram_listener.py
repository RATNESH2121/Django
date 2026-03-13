from telethon import TelegramClient, events
import logging
import asyncio
from signal_parser import SignalParser
from paper_trader import PaperTrader
from live_feed import LiveFeed
import config

# Setup Logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize components
parser = SignalParser()
live_feed = LiveFeed()
trader = PaperTrader(config.TRADES_FILE, live_feed=live_feed)

# Initialize Telegram Client
try:
    api_id = int(config.TELEGRAM_API_ID)
except ValueError:
    api_id = config.TELEGRAM_API_ID 

client = TelegramClient('anon', api_id, config.TELEGRAM_API_HASH)

@client.on(events.NewMessage)
async def handler(event):
    message_text = event.message.message
    chat_id = event.chat_id
    
    # Logic for Commands from User (Saved Messages or Private)
    if event.is_private or (event.is_channel and str(chat_id) == str(config.TARGET_CHANNEL)):
        pass
    else:
        # Ignore other chats
        return

    # Check for /pnl command
    if message_text.lower().startswith('/pnl') or message_text.lower().startswith('/status'):
        logger.info("P&L Command Received")
        summary = trader.get_summary()
        await event.reply(summary)
        return

    # Only parse trade signals from the Targeted Channel users
    if str(chat_id) == str(config.TARGET_CHANNEL) or config.TARGET_CHANNEL == 'me':
        logger.info(f"Processing message from {chat_id}: {message_text}")
        
        # Parse Signal
        trade_signal = parser.parse_message(message_text)
        
        if trade_signal:
            logger.info(f"Signal Detected: {trade_signal}")
            
            # Construct Symbol: e.g. "NIFTY 19500 CE"
            base = trade_signal.get('symbol', 'UNKNOWN')
            strike = trade_signal.get('strike_price', '')
            opt_type = trade_signal.get('strike_type', '')
            
            symbol = f"{base} {strike} {opt_type}".strip()
            symbol = " ".join(symbol.split())

            price = trade_signal['entry_price'] if trade_signal['entry_price'] else 0
            action = trade_signal['action']
            quantity = config.DEFAULT_QUANTITY
            
            # Check Live Price Logic
            current_ltp = live_feed.get_ltp(symbol)
            if current_ltp:
                logger.info(f"Checking Price for {symbol}: Signal {price} vs Market {current_ltp}")
                # "Buy Above" Logic: If signal has a price, we only buy if Market >= Price
                # But for this simple bot, we might just want to check if it's "close enough" 
                # or if the user wants strict logic. 
                # IMPLEMENTATION: If Market < Buy Price, we WARN and SKIP (Simple Safety)
                if action == 'BUY' and price > 0:
                    if current_ltp < price:
                        logger.warning(f"SKIPPING: Market Price {current_ltp} is below Signal Buy Level {price}")
                        # In a real bot, we would add to a 'Watchlist' here.
                        # For now, we skip to avoid buying too early.
                        return 

            # Execute Trade
            result = trader.execute_trade(symbol, quantity, action, signal_price=price)
            logger.info(f"Trade Result: {result}")
            
        else:
             pass

async def main():
    logger.info("Starting Telegram Listener with Live Data Check...")
    if not live_feed.connected:
        logger.warning("!!! LIVE DATA NOT CONNECTED - Running in Signal-Price Mode !!!")
        
    # If phone is still placeholder, pass None so Telethon prompts in terminal
    phone = config.TELEGRAM_PHONE if config.TELEGRAM_PHONE != 'YOUR_PHONE_NUMBER' else None
    await client.start(phone=phone)
    logger.info("Client Started! Listening for messages...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
