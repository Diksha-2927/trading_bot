print("🔥 CLI STARTED")
import argparse
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

symbol = args.symbol.upper()
side = args.side.upper()
order_type = args.type.upper()
quantity = float(args.quantity)
price = float(args.price) if args.price else None

try:
    validate_order(symbol, side, order_type, quantity, price)

    print("\n📌 Order Summary")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {quantity}")
    print(f"Price: {price}")

    result = place_order(symbol, side, order_type, quantity, price)

    if "error" in result:
        print("\n❌ Order Failed:", result["error"])
    else:
        print("\n✅ Order Success")
        print("Order ID:", result.get("orderId"))
        print("Status:", result.get("status"))
        print("Executed Qty:", result.get("executedQty"))
        print("Avg Price:", result.get("avgPrice"))

except Exception as e:
    print("❌ Error:", str(e))