def get_ai_response(user_input, data):
    latest = data.iloc[-1]

    rsi = float(latest["RSI"])
    close = float(latest["Close"])
    ema = float(latest["EMA50"])

    trend = "UPTREND" if close > ema else "DOWNTREND"

    if rsi < 30 and close > ema:
        signal = "BUY"
        reason = "RSI oversold + bullish trend"
    elif rsi > 70 and close < ema:
        signal = "SELL"
        reason = "RSI overbought + bearish trend"
    else:
        signal = "HOLD"
        reason = "Sideways market"

    return f"""
📊 Signal: {signal}
📈 Trend: {trend}
📉 RSI: {round(rsi,2)}

💡 {reason}

🎯 SL: 15 points
🎯 Target: 30 points
"""