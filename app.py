import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

from ai import get_ai_response
from swing_ai import swing_entry_ai

# ---------------- UI ----------------
st.set_page_config(page_title="AI Trading App", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: white;
}
h1, h2, h3 {
    color: #22c55e;
}
</style>
""", unsafe_allow_html=True)

st.title("📈 AI Trading App")

# ---------------- CLEAN MARKET NAMES ----------------
market_options = {
    "NIFTY 50": "^NSEI",
    "SENSEX": "^BSESN",
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS"
}

selected_market = st.selectbox("Select Market", list(market_options.keys()))
symbol = market_options[selected_market]

timeframe = st.selectbox("Timeframe", ["1m", "5m", "15m", "1h"])

# ---------------- DATA ----------------
data = yf.download(symbol, period="1d", interval=timeframe)

if data.empty:
    st.error("No data found")
    st.stop()

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# ---------------- INDICATORS ----------------
data["EMA50"] = data["Close"].ewm(span=50).mean()

delta = data["Close"].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)

avg_gain = gain.rolling(14).mean()
avg_loss = loss.rolling(14).mean()

rs = avg_gain / avg_loss
data["RSI"] = 100 - (100 / (1 + rs))

# ---------------- CHART ----------------
st.subheader(f"📊 {selected_market} Chart")

fig = go.Figure()

fig.add_trace(go.Candlestick(
    x=data.index,
    open=data["Open"],
    high=data["High"],
    low=data["Low"],
    close=data["Close"]
))

fig.add_trace(go.Scatter(
    x=data.index,
    y=data["EMA50"],
    name="EMA50",
    line=dict(color="orange")
))

st.plotly_chart(fig, use_container_width=True)

# ---------------- CURRENT DATA ----------------
latest = data.iloc[-1]

price = float(latest["Close"])
rsi = float(latest["RSI"])
ema = float(latest["EMA50"])

# ---------------- METRICS ----------------
col1, col2, col3 = st.columns(3)

col1.metric("💰 Price", round(price,2))
col2.metric("📉 RSI", round(rsi,2))
col3.metric("📊 Trend", "UP" if price > ema else "DOWN")

# ---------------- SIGNAL ----------------
if rsi < 30 and price > ema:
    signal = "BUY 📈"
elif rsi > 70 and price < ema:
    signal = "SELL 📉"
else:
    signal = "HOLD 🤝"

# ---------------- ALERT ----------------
if "BUY" in signal:
    st.success("🚀 BUY SIGNAL")
elif "SELL" in signal:
    st.error("📉 SELL SIGNAL")
else:
    st.warning("🤝 HOLD")

# ---------------- TRADE SETUP ----------------
entry = price
sl = entry - 15
target = entry + 30

st.subheader("🎯 Trade Setup")

c1, c2, c3 = st.columns(3)
c1.metric("Entry", round(entry,2))
c2.metric("Stop Loss", round(sl,2))
c3.metric("Target", round(target,2))

# ---------------- WIN PROBABILITY ----------------
if signal == "BUY 📈":
    prob = min(90, max(55, 50 + (50 - rsi)))
elif signal == "SELL 📉":
    prob = min(90, max(55, 50 + (rsi - 50)))
else:
    prob = 50

st.subheader("📊 Win Probability")
st.progress(prob / 100)
st.write(f"{round(prob)}% success chance")

# ---------------- RSI ----------------
st.subheader("📉 RSI Indicator")
st.line_chart(data["RSI"])

# ---------------- BACKTEST ----------------
st.subheader("📊 Backtesting")

balance = 10000
wins = 0
losses = 0

for i in range(50, len(data)-1):
    row = data.iloc[i]

    p = row["Close"]
    r = row["RSI"]
    e = row["EMA50"]

    if r < 30 and p > e:
        next_p = data.iloc[i+1]["Close"]
        if next_p > p:
            balance += 30
            wins += 1
        else:
            balance -= 15
            losses += 1

    elif r > 70 and p < e:
        next_p = data.iloc[i+1]["Close"]
        if next_p < p:
            balance += 30
            wins += 1
        else:
            balance -= 15
            losses += 1

st.write(f"💰 Balance: ₹{balance}")
st.write(f"✅ Wins: {wins}")
st.write(f"❌ Losses: {losses}")

if wins + losses > 0:
    acc = (wins / (wins + losses)) * 100
    st.write(f"🎯 Accuracy: {round(acc,2)}%")

# ---------------- AI BOT ----------------
st.markdown("---")
st.subheader("🤖 AI Assistant")

user_input = st.text_input("Ask: Should I buy? Trend? RSI?")

if user_input:
    response = get_ai_response(user_input, data)
    st.info(response)

# ---------------- SWING AI ----------------
st.markdown("---")
st.subheader("🧠 Swing Trading AI")

if st.button("Check Swing Entry"):
    result = swing_entry_ai(data)
    st.success(result)