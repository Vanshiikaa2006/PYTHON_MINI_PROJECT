import os
from getpass import getpass

FILENAME = "passwords.txt"
MASTER_PASSWORD = "admin123"  

def add_password():
    site = input("Enter site name: ")
    username = input("Enter username: ")
    password = getpass("Enter password (hidden): ")

    with open(FILENAME, "a") as file:
        file.write(f"{site},{username},{password}\n")
    print("Password saved successfully!")

def view_passwords():
    if not os.path.exists(FILENAME):
        print("No passwords saved yet.")
        return

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    if not lines:
        print("No passwords found.")
        return

    print("\nSaved Passwords:")
    print("----------------")
    for line in lines:
        site, username, password = line.strip().split(",")
        print(f"Site: {site}\nUsername: {username}\nPassword: {password}\n")

def search_password():
    if not os.path.exists(FILENAME):
        print("No passwords saved yet.")
        return

    site_to_search = input("Enter site name to search: ").lower()
    found = False

    with open(FILENAME, "r") as file:
        for line in file:
            site, username, password = line.strip().split(",")
            if site.lower() == site_to_search:
                print(f"\n🔍 Found Entry:\nSite: {site}\nUsername: {username}\nPassword: {password}")
                found = True
                break

    if not found:
        print("No entry found for that site.")

def main():
    print("==== Password Manager ====")
    master = getpass("Enter master password: ")

    if master != MASTER_PASSWORD:
        print("Incorrect master password. Access denied.")
        return

    while True:
        print("\nOptions:")
        print("1. Add new password")
        print("2. View all passwords")
        print("3. Search password by site")
        print("4. Exit")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            search_password()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
