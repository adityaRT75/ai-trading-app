def predict(data):
    data = data.dropna()
    latest = data.iloc[-1]

    price = float(latest['Close'])
    ema = latest['EMA50']
    rsi = latest['RSI']

    # Strategy
    if price > ema and 50 < rsi < 70:
        signal = "BUY 📈"
        entry = price
        stop_loss = price - 15
        target = price + 30

    elif price < ema and rsi < 40:
        signal = "SELL 📉"
        entry = price
        stop_loss = price + 15
        target = price - 30

    else:
        signal = "HOLD 🤝"
        entry = stop_loss = target = None

    confidence = round(abs(rsi - 50), 2)

    return signal, confidence, entry, stop_loss, target