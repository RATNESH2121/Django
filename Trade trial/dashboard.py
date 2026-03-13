import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from strategy_bot import StrategyBot
from live_feed import LiveFeed
from data_fetcher import DataFetcher
import config
import time
from datetime import datetime
import json
import os

# Page Config
st.set_page_config(page_title="Nifty Breakout Bot - Live Dashboard", layout="wide")

# Custom CSS for Premium Look
st.markdown("""
<style>
    .main { background-color: #0e1117; color: white; }
    .stMetric { background-color: #1a1c24; padding: 15px; border-radius: 10px; border: 1px solid #30363d; }
    .trade-buy { color: #00ff00; font-weight: bold; }
    .trade-sell { color: #ff4b4b; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

def load_trade_history():
    if os.path.exists(config.TRADES_FILE):
        with open(config.TRADES_FILE, 'r') as f:
            return json.load(f)
    return {"portfolio": {}, "history": []}

def main():
    st.title("🚀 Nifty 3-Day Breakout Bot")
    st.subheader("Live Market Monitoring & Trading Simulation")

    # Sidebar Stats
    st.sidebar.header("⚙️ Bot Configuration")
    st.sidebar.info(f"Target: Nifty 50\nStrategy: 3-Day Breakout\nQty: {config.DEFAULT_QUANTITY}")
    
    # Initialize Core Components
    if 'bot' not in st.session_state:
        st.session_state.bot = StrategyBot()
        st.session_state.stats = st.session_state.bot.fetcher.fetch_last_3_days()
        st.session_state.prices = []
        st.session_state.times = []

    stats = st.session_state.stats
    bot = st.session_state.bot

    # Layout: Top Row Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    # --- LIVE DATA LOOP ---
    placeholder = st.empty()

    while True:
        with placeholder.container():
            # 1. Fetch Live Data
            current_price = bot.live_feed.get_ltp("NIFTY 50")
            if not current_price:
                # Fallback for weekends/closed market for simulation
                current_price = stats['last_close'] + (datetime.now().second % 10) 
            
            st.session_state.prices.append(current_price)
            st.session_state.times.append(datetime.now().strftime("%H:%M:%S"))
            
            # Keep only last 50 data points for the chart
            if len(st.session_state.prices) > 50:
                st.session_state.prices.pop(0)
                st.session_state.times.pop(0)

            # 2. Metrics Row
            with col1:
                st.metric("Live Nifty Price", f"₹{current_price:,.2f}", delta=f"{current_price - stats['last_close']:.2f}")
            with col2:
                st.metric("3-Day High (BUY Wall)", f"₹{stats['3_day_high']:.2f}", border=True)
            with col3:
                st.metric("3-Day Low (SELL Wall)", f"₹{stats['3_day_low']:.2f}", border=True)
            with col4:
                trades_data = load_trade_history()
                total_pnl = sum([t['pnl'] for t in trades_data['history']])
                st.metric("Total P&L (Simulated)", f"₹{total_pnl:,.2f}", delta=f"{total_pnl}", delta_color="normal")

            # 3. Main Chart Visualization
            fig = go.Figure()

            # Add Live Price Line
            fig.add_trace(go.Scatter(x=st.session_state.times, y=st.session_state.prices, 
                                     mode='lines+markers', name='Live Nifty 50',
                                     line=dict(color='#00d1ff', width=3)))

            # Add Breakout Walls (Horizontal Lines)
            fig.add_hline(y=stats['3_day_high'], line_dash="dash", line_color="#00ff00", 
                          annotation_text="BUY BREAKOUT ZONE", annotation_position="top left")
            fig.add_hline(y=stats['3_day_low'], line_dash="dash", line_color="#ff4b4b", 
                          annotation_text="SELL BREAKOUT ZONE", annotation_position="bottom left")

            # Background Shading for "No Trade Zone"
            fig.add_hrect(y0=stats['3_day_low'], y1=stats['3_day_high'], fillcolor="gray", opacity=0.1, layer="below", line_width=0)

            fig.update_layout(
                title="Real-Time Market Analysis",
                xaxis_title="Time",
                yaxis_title="Price (Nifty)",
                template="plotly_dark",
                height=500,
                margin=dict(l=20, r=20, t=50, b=20)
            )
            st.plotly_chart(fig, use_container_width=True)

            # 4. Bot Console / Status
            st.subheader("🤖 Bot Activity Feed")
            status_col, trade_col = st.columns([1, 1])

            with status_col:
                st.write("---")
                if current_price > stats['3_day_high']:
                    st.success(f"🎯 BULLISH SIGNAL: Price is above 3-Day High! Bot is looking to BUY.")
                elif current_price < stats['3_day_low'] :
                    st.error(f"🎯 BEARISH SIGNAL: Price is below 3-Day Low! Bot is looking to SELL.")
                else:
                    st.warning(f"⏳ WAITING: Price is inside the 3-day range. No trade action taken.")
                
                st.info(f"Last Stats Update: {datetime.now().strftime('%Y-%m-%d')}")

            with trade_col:
                st.write("---")
                st.write("**Recent Trades (Last 5)**")
                if trades_data['history']:
                    df_history = pd.DataFrame(trades_data['history']).tail(5)
                    st.table(df_history[['symbol', 'action', 'pnl']])
                else:
                    st.write("No trades executed yet.")

            # Update loop
            time.sleep(2)
            st.rerun()

if __name__ == "__main__":
    main()
