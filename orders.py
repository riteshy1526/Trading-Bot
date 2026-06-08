from bot.client import client
from bot.logging_config import logger


def place_market_order(symbol, side, quantity):

    try:
        logger.info(
            f"MARKET ORDER | {symbol} | {side} | {quantity}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Response: {response}")

        return response

    except Exception as e:
        logger.error(str(e))
        raise


def place_limit_order(symbol, side, quantity, price):

    try:
        print("Sending LIMIT order...")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        print("Response received")

        logger.info(f"Response: {response}")

        return response

    except Exception as e:
        print("Exception:", e)
        logger.error(str(e))
        raise