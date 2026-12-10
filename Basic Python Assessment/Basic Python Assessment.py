# PostBoard - simple terminal based community board
# Data is stored in memory only (no database)

import datetime

# all users are stored like this: {"username": "password"}
users = {}

# all posts are stored in a list, each post is a dictionary
posts = []


def register():
    print("\n--- Register ---")
    name = input("Enter username: ").strip()

    # check blank
    if name == "":
        print("Username cannot be empty!")
        return

    # check repeated username
    if name in users:
        print("This username already exists. Try another one.")
        return

    password = input("Enter password: ").strip()
    if password == "":
        print("Password cannot be empty!")
        return

    users[name] = password
    print("Registered successfully! Now you can login.")


def login():
    print("\n--- Login ---")
    attempts = 0

    # only 3 attempts are allowed
    while attempts < 3:
        name = input("Username: ").strip()
        password = input("Password: ").strip()

        if name in users and users[name] == password:
            print("Login successful! Welcome", name)
            return name
        else:
            attempts = attempts + 1
            print("Wrong username or password.", 3 - attempts, "attempts left.")

    print("Too many wrong attempts. Going back to main menu.")
    return None


def create_post(user):
    print("\n--- Create Post ---")
    title = input("Title: ").strip()
    if title == "":
        print("Title cannot be empty!")
        return

    description = input("Description: ").strip()
    if description == "":
        print("Description cannot be empty!")
        return

    choice = input("Auto date? (y/n): ").strip().lower()
    if choice == "y":
        date = str(datetime.date.today())
    else:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        if date == "":
            print("Date cannot be empty!")
            return

    post = {
        "author": user,
        "title": title,
        "date": date,
        "description": description
    }
    posts.append(post)
    print("Post created successfully!")


def show_post(p):
    print("--------------------------------")
    print("Author      :", p["author"])
    print("Title       :", p["title"])
    print("Date        :", p["date"])
    print("Description :", p["description"])


def view_all_posts():
    print("\n--- All Posts ---")
    if len(posts) == 0:
        print("No posts yet.")
        return

    for p in posts:
        show_post(p)
    print("--------------------------------")


def search_posts():
    print("\n--- Search Posts ---")
    name = input("Enter username to search: ").strip()
    if name == "":
        print("Username cannot be empty!")
        return

    found = False
    for p in posts:
        if p["author"] == name:
            show_post(p)
            found = True

    if found:
        print("--------------------------------")
    else:
        print("No posts found for", name)


def user_menu(user):
    # this menu shows after login
    while True:
        print("\n===== PostBoard (", user, ") =====")
        print("1. Create Post")
        print("2. View All Posts")
        print("3. Search Posts by Username")
        print("4. Logout")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_post(user)
        elif choice == "2":
            view_all_posts()
        elif choice == "3":
            search_posts()
        elif choice == "4":
            print("Logged out.")
            break
        else:
            print("Invalid choice, try again.")


def main():
    while True:
        print("\n===== Welcome to PostBoard =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register()
        elif choice == "2":
            user = login()
            if user is not None:
                user_menu(user)
        elif choice == "3":
            print("Thank you! Bye.")
            break
        else:
            print("Invalid choice, try again.")


main()