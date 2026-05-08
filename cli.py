
import argparse

from bot.orders import place_order


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:

        print("\n===== ORDER REQUEST =====")

        print(f"Symbol        : {args.symbol}")
        print(f"Side          : {args.side}")
        print(f"Order Type    : {args.type}")
        print(f"Quantity      : {args.quantity}")

        if args.price:
            print(f"Price         : {args.price}")

        response = place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n===== ORDER SUCCESS =====")

        print(f"Order ID      : {response.get('orderId')}")
        print(f"Symbol        : {response.get('symbol')}")
        print(f"Side          : {response.get('side')}")
        print(f"Order Type    : {response.get('type')}")
        print(f"Status        : {response.get('status')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Average Price : {response.get('avgPrice')}")

    except Exception as e:

        print("\n===== ORDER FAILED =====")
        print(str(e))


if __name__ == "__main__":
    main()