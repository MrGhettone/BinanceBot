import math

def get_price(client, symbol):
    return float(client.get_symbol_ticker(symbol=symbol)['price'])

def get_qty_from_usdc(client, symbol, usdc):
    price = float(client.get_symbol_ticker(symbol=symbol)['price'])
    min_qty, step_size = get_lot_size_info(client, symbol)
    raw_qty = usdc / price

    # Arrotonda alla cifra valida più vicina
    precision = abs(int(round(-math.log10(step_size))))
    qty = math.floor(raw_qty * (10 ** precision)) / (10 ** precision)

    # Se la quantità è sotto la quantità minima, non ordinare
    if qty < min_qty:
        print(f"Quantità troppo piccola ({qty}), sotto il minimo ({min_qty})")
        return None

    return qty

def compra(client, symbol, qty):
    if qty is None:
        print(f"Ordine non eseguito per {symbol}: quantità non valida.")
        return None
    print(f"Acquisto {symbol} qty {qty}")
    return client.order_market_buy(symbol=symbol, quantity=qty)

def vendi(client, symbol, qty):
    if qty is None:
        print(f"Ordine non eseguito per {symbol}: quantità non valida.")
        return None
    print(f"Vendo {symbol} qty {qty}")
    return client.order_market_sell(symbol=symbol, quantity=qty)

def get_lot_size_info(client, symbol):
    info = client.get_symbol_info(symbol)
    for f in info['filters']:
        if f['filterType'] == 'LOT_SIZE':
            return float(f['minQty']), float(f['stepSize'])
    return 0.0, 0.0