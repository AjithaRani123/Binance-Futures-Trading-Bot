from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logger

logger = setup_logger()

def place_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    try:
        logger.info(f"SENT ORDER: {params}")
        response = client.futures_create_order(**params)
        logger.info(f"RECEIVED RESPONSE: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"BINANCE API ERROR: {e.message}")
        raise

    except BinanceRequestException as e:
        logger.error(f"NETWORK ERROR: {str(e)}")
        raise
