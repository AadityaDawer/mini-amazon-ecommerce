from storage import load_data, save_data

USERS_FILE = "Json/users.json"


def register_user():
    users = load_data(USERS_FILE)

    username = input("Enter new username: ").strip()
    password = input("Enter password (min 6 characters): ").strip()

    if len(password) < 6:
        print("Password must be at least 6 characters.")
        return

    for user in users:
        if user["username"] == username:
            print("Username already exists!")
            return

    users.append({
        "username": username,
        "password": password
    })

    save_data(USERS_FILE, users)
    print("Registration successful!")


def login_user():
    users = load_data(USERS_FILE)

    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    for user in users:
        if user["username"] == username and user["password"] == password:
            print("Login successful!")
            return username

    print("Invalid username or password.")
    return None
