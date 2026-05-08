from bot.client import get_client
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):

    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)
    validate_price(order_type, price)

    client = get_client()

    try:

        logger.info(
            f"Placing order | Symbol={symbol} | Side={side} | Type={order_type} | Qty={quantity} | Price={price}"
        )

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.futures_create_order(**params)

        logger.info(f"Order Success | Response={response}")

        return response

    except Exception as e:

        logger.error(f"Order Failed | Error={str(e)}")

        raise e