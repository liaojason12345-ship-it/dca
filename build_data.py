"""Build price JSON files for the DCA calculator artifact (data/<id>.json + data/index.json)."""
import json, os, sys, datetime
import yfinance as yf

SYMBOLS = [
    # id, yahoo, name, market, currency
    ("0050", "0050.TW", "元大台灣50", "tw", "TWD"),
    ("006208", "006208.TW", "富邦台50", "tw", "TWD"),
    ("00878", "00878.TW", "國泰永續高股息", "tw", "TWD"),
    ("0056", "0056.TW", "元大高股息", "tw", "TWD"),
    ("2330", "2330.TW", "台積電", "tw", "TWD"),
    ("VOO", "VOO", "Vanguard S&P 500 ETF", "us", "USD"),
    ("QQQ", "QQQ", "Invesco QQQ", "us", "USD"),
    ("SPY", "SPY", "SPDR S&P 500 ETF", "us", "USD"),
    ("AAPL", "AAPL", "Apple", "us", "USD"),
    ("NVDA", "NVDA", "NVIDIA", "us", "USD"),
    ("BTC", "BTC-USD", "比特幣", "crypto", "USD"),
    ("ETH", "ETH-USD", "以太幣", "crypto", "USD"),
]

def main(out):
    os.makedirs(out, exist_ok=True)
    index = []
    for sid, yh, name, mkt, cur in SYMBOLS:
        df = yf.Ticker(yh).history(start="2000-01-01", interval="1d", auto_adjust=True)
        df = df[df["Close"].notna()]
        if mkt == "tw":
            # 台股有漲跌幅限制（7%/10%），單日跳動超過 11% 代表資料調整錯誤，只保留之後的資料
            r = df["Close"].pct_change().abs()
            bad = r[r > 0.11]
            if len(bad):
                print("TRIM", sid, "before", bad.index[-1].date())
                df = df[df.index >= bad.index[-1]]
        if df.empty:
            print("FAIL", sid); continue
        dates = [ts.date() for ts in df.index]
        d0 = dates[0]
        off, prev = [], d0
        for d in dates:
            off.append((d - prev).days); prev = d
        closes = [float(f"{c:.6g}") for c in df["Close"]]
        rec = {"id": sid, "name": name, "market": mkt, "currency": cur, "source": "Yahoo Finance " + yh,
               "d0": d0.isoformat(), "gap": off, "c": closes}
        with open(os.path.join(out, sid + ".json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, ensure_ascii=False, separators=(",", ":"))
        index.append({"id": sid, "name": name, "market": mkt, "currency": cur,
                      "first": d0.isoformat(), "last": dates[-1].isoformat(), "n": len(dates)})
        print("OK", sid, len(dates), d0, dates[-1])
    tw = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    with open(os.path.join(out, "index.json"), "w", encoding="utf-8") as f:
        json.dump({"updated": tw.strftime("%Y-%m-%d %H:%M"), "symbols": index}, f, ensure_ascii=False, separators=(",", ":"))
    if len(index) < len(SYMBOLS):
        sys.exit(1)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data")
