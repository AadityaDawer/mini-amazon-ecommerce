from storage import load_data

PRODUCTS_FILE = "Json/products.json"


def list_products():
    products = load_data(PRODUCTS_FILE)

    print("\n=== Available Products ===")

    for product in products:
        print(f"ID: {product['product_id']}")
        print(f"Name: {product['name']}")
        print(f"Price: ${product['price']}")
        print(f"Stock: {product['stock']}")
        print("------------------------")


def search_products():
    products = load_data(PRODUCTS_FILE)

    keyword = input("Enter product name to search: ").lower()

    found = False

    for product in products:
        if keyword in product["name"].lower():
            print(f"\nFound: {product['name']}")
            print(f"Price: ${product['price']}")
            print(f"Stock: {product['stock']}")
            found = True

    if not found:
        print("No matching product found.")
