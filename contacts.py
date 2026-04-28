contacts = []

def menu():
    print("\nContact Book")
    print("1. View Contacts")
    print("2. Add Contact")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        if len(contacts) == 0:
            print("No contacts found.")
        else:
            for i, person in enumerate(contacts, start=1):
                print(str(i) + ".", person["name"], "-", person["phone"])

    elif choice == "2":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        contacts.append({"name": name, "phone": phone})
        print("Contact added.")

    elif choice == "3":
        search = input("Enter name to search: ").lower()
        found = False

        for person in contacts:
            if person["name"].lower() == search:
                print("Found:", person["name"], "-", person["phone"])
                found = True

        if not found:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter name to delete: ").lower()

        for person in contacts:
            if person["name"].lower() == name:
                contacts.remove(person)
                print("Contact deleted.")
                break
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid choice.")