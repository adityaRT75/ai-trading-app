def swing_entry_ai(data):
    latest = data.iloc[-1]

    close = float(latest["Close"])
    ema = float(latest["EMA50"])
    rsi = float(latest["RSI"])

    if close > ema:
        trend = "UPTREND"
    else:
        trend = "DOWNTREND"

    if trend == "UPTREND" and 40 < rsi < 60:
        decision = "✅ GOOD SWING ENTRY"
        reason = "Healthy pullback in uptrend"
    elif trend == "UPTREND" and rsi > 70:
        decision = "⚠️ WAIT"
        reason = "Overbought"
    elif trend == "DOWNTREND":
        decision = "❌ AVOID"
        reason = "Downtrend"
    else:
        decision = "⚠️ NO CLEAR SETUP"
        reason = "Sideways"

    entry = close
    sl = entry - 20
    target = entry + 50

    return f"""
🧠 SWING AI

📊 {decision}
📈 Trend: {trend}
📉 RSI: {round(rsi,2)}

💰 Entry: {round(entry,2)}
🛑 SL: {round(sl,2)}
🎯 Target: {round(target,2)}

💡 {reason}
"""