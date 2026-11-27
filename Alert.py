"""
alert.py - sends a phone notification with trend signals. It NEVER trades.
You decide whether to trade, and how much.
Run once per call (schedule it daily after the market closes).
"""
import os
import requests
import yfinance as yf

WATCHLIST = [s.strip().upper() for s in
             os.environ.get("WATCHLIST", "SPY,QQQ,AAPL").split(",") if s.strip()]
TOPIC = os.environ.get("NTFY_TOPIC", "")


def trend_score(sym):
    hist = yf.Ticker(sym).history(period="1y")
    if hist.empty or len(hist) < 200:
        raise ValueError("not enough price history")
    close = hist["Close"].astype(float)
    price = float(close.iloc[-1])
    sma20 = float(close.rolling(20).mean().iloc[-1])
    sma50 = float(close.rolling(50).mean().iloc[-1])
    sma200 = float(close.rolling(200).mean().iloc[-1])
    mom = price / float(close.ilo
