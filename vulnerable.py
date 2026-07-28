# Intentionally insecure code for testing
def authenticate(username, password):
    if password == "admin123":
        print("Welcome Admin!")
    else:
        print("Access Denied")
