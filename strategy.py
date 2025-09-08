from utils import get_price, get_qty_from_usdc, compra, vendi
from db_utilities import log_trade

def breakout(client, symbol, prezzo, capitale, quantita, prezzo_acquisto):
    if quantita == 0:
        quantita = get_qty_from_usdc(client, symbol, capitale * 0.5)
        # print(f"Compra breakout {quantita}")
        compra(client, symbol, quantita)
        log_trade(symbol, 'BREAKOUT BUY', quantita, prezzo)
        prezzo_acquisto = prezzo
    elif prezzo >= prezzo_acquisto * 1.05:
        # print(f"Vendi breakout {quantita}")
        vendi(client, symbol, quantita)
        log_trade(symbol, 'BREAKOUT SELL', quantita, prezzo)
        quantita = 0;
        prezzo_acquisto = None
    return quantita, prezzo_acquisto

def short(client, symbol, prezzo, capitale, quantita, prezzo_acquisto):
    if quantita == 0:
        quantita = get_qty_from_usdc(client, symbol, capitale * 0.1)
        if prezzo <= prezzo_acquisto * 0.99 and quantita * prezzo > 5:
            # print(f"Compra short {quantita}")
            compra(client, symbol, quantita)
            log_trade(symbol, 'SHORT BUY', quantita, prezzo)
        else:
            quantita = 0

    elif quantita > 0:
        if prezzo >= prezzo_acquisto * 1.01 and quantita * prezzo > 5:
            # print(f"Vendi short {quantita}")
            vendi(client, symbol, quantita)
            log_trade(symbol, 'SHORT SELL', quantita, prezzo)
            quantita = 0
            prezzo_acquisto = prezzo
    return quantita, prezzo_acquisto

def long(client, symbol, prezzo, capitale, quantita, prezzo_acquisto):
    if quantita == 0:
        quantita = get_qty_from_usdc(client, symbol, capitale * 0.1)
        if prezzo >= prezzo_acquisto * 1.005 and quantita * prezzo > 5:
            # print(f"Compra long {quantita}")
            compra(client, symbol, quantita)
            log_trade(symbol, 'LONG BUY', quantita, prezzo)
        else:
            quantita = 0

    elif prezzo >= prezzo_acquisto * 1.025 and quantita * prezzo > 5:
        # print(f"Vendi long {quantita}")
        vendi(client, symbol, quantita)
        log_trade(symbol, 'LONG SELL', quantita, prezzo)
        quantita = 0
        prezzo_acquisto = prezzo
    return quantita, prezzo_acquisto
        

def dca(client, symbol, prezzo, capitale, quantita, prezzo_acquisto, livelli):
    if not livelli:
        qty = get_qty_from_usdc(client, symbol, capitale * 0.05)
        # print(f"Compra dca {qty}")
        compra(client, symbol, qty)
        log_trade(symbol, 'DCA BUY', qty, prezzo)
        livelli.append({'prezzo': prezzo, 'qty': qty})
        quantita += qty
    else:
        media = sum([l['prezzo'] * l['qty'] for l in livelli]) / sum([l['qty'] for l in livelli])
        drawdown = (prezzo - media) / media
        # print(f"drawdown dca {drawdown}")

        if drawdown <= -0.025:
            fattore = 2 ** len(livelli)
            usdc = capitale * 0.05 * fattore
            qty = get_qty_from_usdc(client, symbol, usdc)
            if qty * prezzo > 5:
                compra(client, symbol, qty)
                log_trade(symbol, 'DCA BUY', qty, prezzo)
                livelli.append({'prezzo': prezzo, 'qty': qty})
                # print(f"Compra dca {qty}")
                quantita += qty
        elif drawdown >= 0.015 and quantita * prezzo > 5:
            # print(f"Vendi dca {quantita}")
            vendi(client, symbol, quantita)
            log_trade(symbol, 'DCA SELL', quantita, prezzo)
            quantita = 0
            livelli = []
            prezzo_acquisto = None
    return quantita, prezzo_acquisto, livelli
