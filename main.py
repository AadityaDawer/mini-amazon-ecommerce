from users import register_user, login_user
from products import list_products, search_products
from cart import add_to_cart, view_cart
from orders import checkout, view_order_history


def main():
    while True:
        print("\n=== Welcome to Mini Amazon ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            register_user()

        elif choice == "2":
            user = login_user()
            if user:
                store_menu(user)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


def store_menu(username):
    while True:
        print(f"\n=== Store Menu (Logged in as {username}) ===")
        print("1. Browse Products")
        print("2. Search Products")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. View Order History")
        print("7. Logout")

        choice = input("Choose an option: ")

        if choice == "1":
            list_products()

        elif choice == "2":
            search_products()

        elif choice == "3":
            add_to_cart(username)

        elif choice == "4":
            view_cart(username)

        elif choice == "5":
            checkout(username)

        elif choice == "6":
            view_order_history(username)

        elif choice == "7":
            print("Logging out...")
            break

        else:
            print("Invalid choice.")


main()
