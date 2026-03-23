import yfinance as yf

def get_data(symbol, interval):
    if interval == "1m":
        period = "1d"
    elif interval == "5m":
        period = "5d"
    elif interval == "15m":
        period = "5d"
    elif interval == "1h":
        period = "1mo"
    else:
        period = "5d"

    data = yf.download(symbol, period=period, interval=interval)

    # Fix column issue
    data.columns = [col[0] if isinstance(col, tuple) else col for col in data.columns]

    return data