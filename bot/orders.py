import logging

logger = logging.getLogger(__name__)

def place_market_order(client, symbol, side, quantity):
    try:
        response = client.place_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"Market Order Response: {response}")
        return response
    except Exception as e:
        logger.error(f"Market order failed: {e}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    try:
        response = client.place_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logger.info(f"Limit Order Response: {response}")
        return response
    except Exception as e:
        logger.error(f"Limit order failed: {e}")
        raise
