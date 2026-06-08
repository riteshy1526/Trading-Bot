from urllib import response

from bot.cli import get_args
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

from bot.orders import (
    place_market_order,
    place_limit_order
)


def main():

    try:

        args = get_args()

        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        print("\n===== ORDER SUMMARY =====")
        print("Symbol:", symbol)
        print("Side:", side)
        print("Type:", order_type)
        print("Quantity:", quantity)

        if order_type == "MARKET":

            response = place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            if args.price is None:
                raise ValueError(
                    "Price required for LIMIT order"
                )

            response = place_limit_order(
                symbol,
                side,
                quantity,
                args.price
            )
        print("\n===== ORDER RESPONSE =====")
        print(response)    

        print("\n===== SUCCESS =====")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        print("Average Price:", response.get("avgPrice", "N/A"))

    except Exception as e:
        print("\nFAILED")
        print(e)


if __name__ == "__main__":
    main()