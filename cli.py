import argparse

from bot.client import get_client
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type
)
from bot.logging_config import (
    setup_logger
)

# Initialize logging
setup_logger()

# CLI arguments
parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument(
    "--symbol",
    required=True,
    help="Trading pair (e.g., BTCUSDT)"
)

parser.add_argument(
    "--side",
    required=True,
    help="BUY or SELL"
)

parser.add_argument(
    "--type",
    required=True,
    help="MARKET or LIMIT"
)

parser.add_argument(
    "--quantity",
    required=True,
    type=float,
    help="Order quantity"
)

parser.add_argument(
    "--price",
    type=float,
    help="Price required for LIMIT orders"
)

args = parser.parse_args()

try:
    # Validate inputs
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)

    if order_type == "LIMIT" and args.price is None:
        raise ValueError(
            "Price is required for LIMIT orders."
        )

    # Create Binance client
    client = get_client()

    # Place order
    response = place_order(
        client,
        args.symbol,
        side,
        order_type,
        args.quantity,
        args.price
    )

    # Request Summary
    print("\n==============================")
    print("      ORDER REQUEST")
    print("==============================")
    print(f"Symbol      : {args.symbol}")
    print(f"Side        : {side}")
    print(f"Order Type  : {order_type}")
    print(f"Quantity    : {args.quantity}")

    if args.price:
        print(f"Price       : {args.price}")

    # Response Summary
    print("\n==============================")
    print("     ORDER RESPONSE")
    print("==============================")
    print(f"Order ID    : {response.get('orderId')}")
    print(f"Status      : {response.get('status')}")
    print(f"ExecutedQty : {response.get('executedQty')}")
    print(f"Avg Price   : {response.get('avgPrice', 'N/A')}")

    print("\n✅ Order submitted successfully.")

except ValueError as e:
    print("\n❌ Validation Error")
    print(e)

except Exception as e:
    print("\n❌ Order Failed")
    print(e)