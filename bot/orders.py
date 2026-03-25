from typing import Optional
from .client import BinanceTestnetClient
from .logging_config import logger

def place_market_order(client: BinanceTestnetClient, symbol: str, side: str, quantity: float):
    """
    Places a MARKET order on the Binance Futures Testnet.
    """
    logger.info(f"Attempting to place MARKET {side} order for {quantity} {symbol}")
    return client.place_futures_order(
        symbol=symbol.upper(),
        side=side.upper(),
        order_type='MARKET',
        quantity=float(quantity)
    )

def place_limit_order(client: BinanceTestnetClient, symbol: str, side: str, quantity: float, price: float):
    """
    Places a LIMIT order on the Binance Futures Testnet.
    """
    logger.info(f"Attempting to place LIMIT {side} order for {quantity} {symbol} at {price}")
    return client.place_futures_order(
        symbol=symbol.upper(),
        side=side.upper(),
        order_type='LIMIT',
        quantity=float(quantity),
        price=float(price)
    )

def place_order_based_on_type(client: BinanceTestnetClient, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None):
    """
    Helper function to place an order based on string type.
    """
    order_type_upper = order_type.upper()
    if order_type_upper == 'MARKET':
        return place_market_order(client, symbol, side, quantity)
    elif order_type_upper == 'LIMIT':
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        return place_limit_order(client, symbol, side, quantity, price)
    else:
        raise ValueError(f"Unsupported order type: {order_type}")
