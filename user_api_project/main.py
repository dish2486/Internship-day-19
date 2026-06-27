from api_utils import (
    fetch_users,
    save_users,
    load_users
)

from search_utils import (
    search_by_name,
    search_by_city,
    search_by_company
)


def display_users(users):

    if not users:
        print("No Records Found")
        return

    for user in users:

        print("\n" + "-" * 50)
        print("Name    :", user["name"])
        print("Email   :", user["email"])
        print("Phone   :", user["phone"])
        print("Company :", user["company"]["name"])
        print("City    :", user["address"]["city"])


api_data = fetch_users()

if api_data:
    save_users(api_data)

users = load_users()

while True:

    print("\n===== USER DIRECTORY =====")
    print("1. View All Users")
    print("2. Search By Name")
    print("3. Search By City")
    print("4. Search By Company")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        display_users(users)

    elif choice == "2":

        keyword = input("Enter Name: ")

        results = search_by_name(users, keyword)

        display_users(results)

    elif choice == "3":

        keyword = input("Enter City: ")

        results = search_by_city(users, keyword)

        display_users(results)

    elif choice == "4":

        keyword = input("Enter Company Name: ")

        results = search_by_company(users, keyword)

        display_users(results)

    elif choice == "5":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")
        