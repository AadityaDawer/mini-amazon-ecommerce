from storage import load_data, save_data

CARTS_FILE = "Json/carts.json"
PRODUCTS_FILE = "Json/products.json"


def add_to_cart(username):
    carts = load_data(CARTS_FILE)
    products = load_data(PRODUCTS_FILE)

    print("\n=== Available Products ===")
    for product in products:
        print(f"{product['product_id']} - {product['name']} (${product['price']}) Stock: {product['stock']}")

    product_id = input("Enter Product ID to add: ").strip()

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity.")
        return

    product = None
    for p in products:
        if p["product_id"] == product_id:
            product = p
            break

    if not product:
        print("Product not found.")
        return

    if quantity <= 0:
        print("Quantity must be greater than 0.")
        return

    if quantity > product["stock"]:
        print("Not enough stock available.")
        return

    user_cart = None
    for cart in carts:
        if cart["username"] == username:
            user_cart = cart
            break

    if not user_cart:
        user_cart = {"username": username, "items": []}
        carts.append(user_cart)

    for item in user_cart["items"]:
        if item["product_id"] == product_id:
            item["quantity"] += quantity
            break
    else:
        user_cart["items"].append({
            "product_id": product_id,
            "quantity": quantity
        })

    save_data(CARTS_FILE, carts)
    print("Item added to cart!")


def view_cart(username):
    carts = load_data(CARTS_FILE)
    products = load_data(PRODUCTS_FILE)

    for cart in carts:
        if cart["username"] == username:
            if not cart["items"]:
                print("Your cart is empty.")
                return

            print("\n=== Your Cart ===")
            total = 0

            for item in cart["items"]:
                for p in products:
                    if p["product_id"] == item["product_id"]:
                        subtotal = p["price"] * item["quantity"]
                        total += subtotal
                        print(f"{p['name']} x {item['quantity']} = ${subtotal}")

            print(f"Total = ${total}")
            return

    print("Your cart is empty.")
