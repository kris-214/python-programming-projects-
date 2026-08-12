def save_password(password):
    with open("password_history.txt", "a") as file:
        file.write(password + "\n")


def get_history():
    try:
        with open("password_history.txt", "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []


def clear_history():
    with open("password_history.txt", "w") as file:
        pass