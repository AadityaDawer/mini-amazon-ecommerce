from storage import load_data, save_data
from datetime import datetime

CARTS_FILE = "Json/carts.json"
PRODUCTS_FILE = "Json/products.json"
ORDERS_FILE = "Json/orders.json"


def checkout(username):
    carts = load_data(CARTS_FILE)
    products = load_data(PRODUCTS_FILE)
    orders = load_data(ORDERS_FILE)

    user_cart = None
    for cart in carts:
        if cart["username"] == username:
            user_cart = cart
            break

    if not user_cart or not user_cart["items"]:
        print("Your cart is empty.")
        return

    total = 0
    order_items = []

    for item in user_cart["items"]:
        for product in products:
            if product["product_id"] == item["product_id"]:
                if item["quantity"] > product["stock"]:
                    print(f"Not enough stock for {product['name']}")
                    return

                subtotal = product["price"] * item["quantity"]
                total += subtotal

                order_items.append({
                    "product_id": product["product_id"],
                    "name": product["name"],
                    "quantity": item["quantity"],
                    "unit_price": product["price"]
                })

    for item in user_cart["items"]:
        for product in products:
            if product["product_id"] == item["product_id"]:
                product["stock"] -= item["quantity"]

    order_id = f"O{len(orders)+1:04}"

    new_order = {
        "order_id": order_id,
        "username": username,
        "items": order_items,
        "total": total,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    orders.append(new_order)

    save_data(PRODUCTS_FILE, products)
    save_data(ORDERS_FILE, orders)

    user_cart["items"] = []
    save_data(CARTS_FILE, carts)

    print("\n=== ORDER RECEIPT ===")
    print(f"Order ID: {order_id}")
    print(f"Total: ${total}")
    print("Purchase successful!")


def view_order_history(username):
    orders = load_data(ORDERS_FILE)

    user_orders = [order for order in orders if order["username"] == username]

    if not user_orders:
        print("No orders found.")
        return

    print("\n=== Your Order History ===")

    for order in user_orders:
        print("\n----------------------------")
        print(f"Order ID: {order['order_id']}")
        print(f"Date: {order['timestamp']}")
        print("Items:")

        for item in order["items"]:
            subtotal = item["unit_price"] * item["quantity"]
            print(f"- {item['name']} x {item['quantity']} = ${subtotal}")

        print(f"Total: ${order['total']}")
