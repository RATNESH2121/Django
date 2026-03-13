# Nifty 50 Historical Strategy Bot

## How it Works
1.  **Startup**: Fetches the **Last 3 Days** of Nifty 50 data (from Yahoo Finance).
2.  **Analysis**: Calculates the **Highest High** and **Lowest Low** of these 3 days.
3.  **Live Loop**:
    *   Connects to Alice Blue for Real-Time Price.
    *   **BUY Signal**: If Price > 3-Day High.
    *   **SELL Signal**: If Price < 3-Day Low.
4.  **Execution**: Places a Paper Trade (Buying Nifty CE for Long, Nifty PE for Short).

## Setup

1.  **Edit `config.py`**:
    *   Add **Alice Blue User ID & API Key** (Required for Live Prices).
    *   Telegram keys are NOT needed anymore.

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run**:
    ```bash
    python main.py
    ```

## Strategy Logic
*   **Cooldown**: After a trade, the bot waits 5 minutes before trading again.
*   **Instrument Selection**: Automatically picks the At-The-Money (ATM) Strike (e.g., NIFTY 19500 CE).

## Troubleshooting
*   **"Live Data Not Configured"**: Update `config.py`. The bot will fail if it can't get live prices.
*   **"Not enough data"**: Ensure you have internet access for `yfinance` to work.
