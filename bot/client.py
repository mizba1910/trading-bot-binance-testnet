from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        self.client = Client(
            os.getenv("BINANCE_API_KEY"),
            os.getenv("BINANCE_API_SECRET")
        )

        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        self.set_leverage("BTCUSDT", 10)

    def set_leverage(self, symbol, leverage):
        try:
            self.client.futures_change_leverage(
                symbol=symbol,
                leverage=leverage
            )
        except Exception as e:
            print("Leverage set warning:", e)

    def place_order(self, **kwargs):
        return self.client.futures_create_order(**kwargs)
