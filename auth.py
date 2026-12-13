# """
# auth.py - Week 9: register and log in from the terminal.

# Passwords are hashed with bcrypt. Users are kept in DATA/users.txt, one per line: username,hash

# Run it:  python auth.py
# """

# from pathlib import Path
# import sqlite3

# import bcrypt

# DB_PATH = Path(__file__).parent / "network.db"

# def init_db(db_path=DB_PATH):
#     """Ensure the users table exists."""
#     with sqlite3.connect(db_path) as conn:
#         conn.execute(
#             """
#             CREATE TABLE IF NOT EXISTS users (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 username TEXT UNIQUE NOT NULL,
#                 password_hash TEXT NOT NULL
#             )
#             """
#         )


# def generate_hash(password):
#     """Turn a password into a bcrypt hash (returned as text)."""
#     byte_password = password.encode("utf-8")
#     salt = bcrypt.gensalt()
#     hashed = bcrypt.hashpw(byte_password, salt)
#     return hashed.decode("utf-8")


# def is_valid_hash(password, hashed):
#     """True if the password matches the stored hash."""
#     return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


# def user_exists(username, db_path=DB_PATH):
#     """True if this username is already in the users table."""
#     init_db(db_path)
#     clean_username = username.strip().lower()
#     with sqlite3.connect(db_path) as conn:
#         row = conn.execute(
#             "SELECT 1 FROM users WHERE LOWER(username) = ?",
#             (clean_username,),
#         ).fetchone()
#     return row is not None


# def register_user(username, password, db_path=DB_PATH):
#     """Add a new user to network.db. Returns (True or False, a message)."""
#     username = username.strip()
#     if username == "" or "," in username:
#         return False, "Username cannot be empty or contain a comma."
#     if len(password) < 8:
#         return False, "Password must be at least 8 characters."
#     if user_exists(username, db_path):
#         return False, "That username is already taken."

#     init_db(db_path)
#     with sqlite3.connect(db_path) as conn:
#         conn.execute(
#             "INSERT INTO users (username, password_hash) VALUES (?, ?)",
#             (username, generate_hash(password)),
#         )
#     return True, "Registered. You can log in now."


# def login_user(username, password, db_path=DB_PATH):
#     """Check a username and password against network.db. Returns (True or False, a message)."""
#     init_db(db_path)
#     clean_username = username.strip().lower()
#     with sqlite3.connect(db_path) as conn:
#         stored = conn.execute(
#             "SELECT password_hash FROM users WHERE LOWER(username) = ?",
#             (clean_username,),
#         ).fetchone()

#     if stored and is_valid_hash(password, stored[0]):
#         return True, "Welcome back!"
#     return False, "Wrong username or password."      # the same message for both problems, on purpose


# def main():
#     """A small menu to try it out."""
#     init_db()
#     while True:
#         print("\n1. Register\n2. Log in\n3. Exit")
#         choice = input("> ")
#         if choice == "3":
#             print("Goodbye!")
#             break
#         if choice in ("1", "2"):
#             name = input("Username: ")
#             password = input("Password: ")
#             if choice == "1":
#                 ok, message = register_user(name, password)
#             else:
#                 ok, message = login_user(name, password)
#             print(("OK: " if ok else "NO: ") + message)


# if __name__ == "__main__":
#     main()