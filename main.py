from binance.client import Client
from collections import deque
import time
from strategy import breakout, short, long, dca
from utils import get_price, get_qty_from_usdc
from db_utilities import init_db
from dotenv import load_dotenv
import os
import sqlite3

load_dotenv()  # carica le variabili dal file .env

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
CAPITALE_INIZIALE = float(os.getenv("CAPITALE_INIZIALE"))
SYMBOL = os.getenv("SYMBOL")

client = Client(API_KEY, API_SECRET)

price_window = deque(maxlen=30)

# capitale_libero = CAPITALE_INIZIALE

# Memoria breakout
quantita_bout = 0
prezzo_acquisto_bout = None

# Memoria dca
quantita_dca = 0
prezzo_acquisto_dca = None
dca_livelli = []

# Memoria short 
quantita_short = 0
prezzo_acquisto_short = get_price(client, SYMBOL)

# Memoria long
quantita_long = 0
prezzo_acquisto_long = get_price(client, SYMBOL)

time.sleep(1)

def main():
    global capitale_libero,quantita_dca, prezzo_acquisto_dca, dca_livelli, quantita_bout, prezzo_acquisto_bout, quantita_short, prezzo_acquisto_short, quantita_long, prezzo_acquisto_long
    init_db()
    while True:
        try:
            capitale_libero = CAPITALE_INIZIALE

            prezzo = get_price(client, SYMBOL)

            # print(f" ")
            # print(f"BREAKOUT")

            # capitale_libero = 0
            # account_info = client.get_account()
            # for asset in account_info['balances']:
            #     free = float(asset['free'])
            #     if asset['asset'] == 'USDC':
            #         capitale_libero+= free
            #     if asset['asset'] == 'SOL':
            #         capitale_libero+= (free * prezzo)

            # print(f"Cpitale libero {capitale_libero}")

            quantita_bout, prezzo_acquisto_bout = breakout(client, SYMBOL, prezzo, capitale_libero, quantita_bout, prezzo_acquisto_bout)

            # print(f" ")
            # print(f"DCA")

            capitale_libero-= quantita_bout * prezzo
            # print(f"Cpitale libero {capitale_libero}")

            quantita_dca, prezzo_acquisto_dca, dca_livelli = dca(client, SYMBOL, prezzo, capitale_libero, quantita_dca, prezzo_acquisto_dca, dca_livelli)

            # print(f" ")
            # print(f"SHORT")

            capitale_libero-= quantita_dca * prezzo
            # print(f"Cpitale libero {capitale_libero}")

            quantita_short, prezzo_acquisto_short = short(client, SYMBOL, prezzo, capitale_libero, quantita_short, prezzo_acquisto_short)

            # print(f" ")
            # print(f"LONG")

            capitale_libero-= quantita_short * prezzo
            # print(f"Cpitale libero {capitale_libero}")

            quantita_long, prezzo_acquisto_long = long(client, SYMBOL, prezzo, capitale_libero, quantita_long, prezzo_acquisto_long)

            capitale_libero-= quantita_long * prezzo
            # print(f" ")
            # print(f"Fine ")
            # print(f"Cpitale libero {capitale_libero}")

            time.sleep(10)
        except Exception as e:
            print("Errore:", e)
            time.sleep(60)

if __name__ == '__main__':
    main()
