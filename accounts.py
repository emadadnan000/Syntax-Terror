#<---------------------FILE DESCRIPTION---------------------------------->
#This file creates accounts and checks logins, 
# and it never stores a password as typed, only a scrambled version.

#import json handles the users file, 
#and import hashlib brings Python's hashing tools.

#USERS_FILE = "users.json", MIN_NAME = 3 and MIN_PASSWORD = 4 
#are constants: the file name and the shortest allowed name and password.
#<----------------------------------------------------------------------->



import json
import hashlib

USERS_FILE = "users.json"
MIN_NAME = 3
MIN_PASSWORD = 4

#Return a dictionary of username -> stored password.
#Return {} if the file is missing, empty or damaged.
def load_users():
    try:
        with open(USERS_FILE, "r") as file:
            content = file.read().strip()
            if not content:
                return {}
            users = json.loads(content)
    except:
        return {}
    if not isinstance(users, dict):
        return {}
    return users

#Write the whole users dictionary to USERS_FILE.
def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent = 2)

#Return the scrambled (hashed) text of a password.
def scramble_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


#Return an error message if the details are not allowed,
# or if they are fine.
def check_new_account(username, password, users):
    if len(username) < MIN_NAME:
        return f"Username needs at least {MIN_NAME} characters."
    if " " in username:
        return "Username cannot contain spaces."
    if username.lower() == "guest":
        return "That name is reserved."
    if len(password) < MIN_PASSWORD:
        return f"Password needs at least {MIN_PASSWORD} characters."
    for existing in users:
        if existing.lower() == username.lower():
            return "That username is already taken."
    return ""

#Create an account. Return (True or False, message).
def register(username, password):
    username = username.strip()
    users = load_users()
    problem = check_new_account(username, password, users)
    if problem != "":
        return False, problem
    users[username] = scramble_password(password)
    save_users(users)
    return True, "Account Created!."


#Check a login. Return (True or False, message).
def login(username, password):
    username = username.strip()
    users = load_users()
    if username not in users or users[username] != scramble_password(password):
        return False, "Wrong username or password."
    return True, "Welcome back, "+ username+"!"


#Ask for a username and password. Return them as a pair.
def ask_details():
    username = input("Username: ").strip()
    password = input("Password: ")
    return username, password


#Show Register / Login / Guest until one works.
#Return the username to use for this session.
def login_menu():
    while True:
        print("\n1, Register")
        print("2, Login")
        print("3, Play as Guest")
        choice = input("Enter number: ").strip()
        if choice == "3":
            return "Guest"
        if choice == "1" or choice == "2":
            username, password = ask_details()
            if choice == "1":
                ok, message = register(username, password)
            else:
                ok, message = login(username, password)
            print(message)
            if ok:
                return username.strip()
        else:
            print("Please enter a number from the list.")


# -----------------------------------------#
# TESTING YOUR CODE                        #
# -----------------------------------------#
# The code below runs only when this file is executed directly.
if __name__ == "__main__":
    # ----------------------------------------------#
    # TESTING YOUR CODE ON VISIBLE TEST CASES       #
    # Run this file and manually check whether      #
    # your function produces the expected output.   #
    # ----------------------------------------------#
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        USERS_FILE = os.path.join(tmpdir, "users.json")

        print(load_users())
        # Should print:
        # {}

        print(check_new_account("ab", "1234", {}))
        # Should print:
        # Username needs at least 3 characters.

        print(register("alice", "secret"))
        # Should print:
        # (True, 'Account Created!.')

        print(login("alice", "secret"))
        # Should print:
        # (True, 'Welcome back, alice!')

        print(login("alice", "wrong"))
        # Should print:
        # (False, 'Wrong username or password.')
