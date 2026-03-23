from newsapi import NewsApiClient
from textblob import TextBlob

API_KEY = "YOUR_API_KEY"

def get_news_sentiment(query="stock market"):
    try:
        newsapi = NewsApiClient(api_key=API_KEY)

        articles = newsapi.get_everything(q=query, language="en", page_size=5)

        sentiments = []
        titles = []

        for article in articles['articles']:
            text = article['title']
            titles.append(text)

            analysis = TextBlob(text)
            sentiments.append(analysis.sentiment.polarity)

        if not sentiments:
            return "Neutral 🤝", []

        avg = sum(sentiments) / len(sentiments)

        if avg > 0:
            return "Bullish 📈", titles
        elif avg < 0:
            return "Bearish 📉", titles
        else:
            return "Neutral 🤝", titles

    except:
        return "News unavailable ⚠️", []