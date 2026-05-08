import os
import time

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")


def get_client():
    client = Client(API_KEY, API_SECRET)

    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    server_time = client.get_server_time()

    system_time = int(time.time() * 1000)

    client.timestamp_offset = server_time["serverTime"] - system_time

    return client