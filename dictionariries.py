#Shallow copy
# import copy
#
# original = {
#     "name": "Alice",
#     "marks": [90, 95, 88]
# }
#
# shallow = original.copy()   # or copy.copy(original)
#
# shallow["name"] = "Bob"
# shallow["marks"].append(100)
#
# print("Original:", original)
# print("Shallow:", shallow)
#
# #Deep copy
#
# import copy
#
# original = {
#     "name": "Alice",
#     "skills": ["Python", "Java"],
#     "details": {"age": 25}
# }
#
# deep_copy = copy.deepcopy(original)
#
# deep_copy["name"] = "Bob"
# deep_copy["skills"].append("C++")
# deep_copy["details"]["age"] = 30
#
# print("Original:", original)
# print("Deep Copy:", deep_copy)


# Address Book Program (Beginner Friendly)

address_book = {}   # empty dictionary


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    address = input("Enter address: ")

    address_book[name] = {
        "phone": phone,
        "address": address
    }

    print("Contact added successfully!\n")


def display_contacts():
    if not address_book:
        print("Address book is empty.\n")
        return

    for name, details in address_book.items():
        print("Name:", name)
        print("Phone:", details["phone"])
        print("Address:", details["address"])
        print("-" * 20)
    print()


def search_contact():
    name = input("Enter name to search: ")

    if name in address_book:
        print("Name:", name)
        print("Phone:", address_book[name]["phone"])
        print("Address:", address_book[name]["address"])
    else:
        print("Contact not found.")
    print()


def remove_contact():
    name = input("Enter name to remove: ")

    if name in address_book:
        del address_book[name]
        print("Contact removed successfully.")
    else:
        print("Contact not found.")
    print()


def main():
    while True:
        print("📒 Address Book Menu")
        print("1. Add Contact")
        print("2. Display All Contacts")
        print("3. Search Contact")
        print("4. Remove Contact")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            display_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            remove_contact()
        elif choice == "5":
            print("Thank you for using Address Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")


main()
