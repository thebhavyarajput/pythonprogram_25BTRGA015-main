from datetime import datetime


def add_contact(contact_list):
    name = input("Enter contact name: ").strip().title()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip().lower()
    city = input("Enter city: ").strip().title()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    contact_entry = {
        "name": name,
        "phone": phone,
        "email": email,
        "city": city,
        "updated_at": timestamp,
    }
    contact_list.append(contact_entry)
    print(f"Contact '{name}' added successfully at {timestamp}.")


def display_contacts(contact_list):
    if not contact_list:
        print("Contact book is empty.")
        return

    print("\n--- All Contacts ---")
    for idx, contact in enumerate(contact_list, start=1):
        print(
            f"{idx}. Name: {contact['name']} | Phone: {contact['phone']} | "
            f"Email: {contact['email']} | City: {contact['city']} | "
            f"Last Updated: {contact['updated_at']}"
        )


def search_contacts(contact_list):
    keyword = input("Enter name or city to search: ").strip().lower()
    matches = [
        contact
        for contact in contact_list
        if keyword in contact["name"].lower() or keyword in contact["city"].lower()
    ]
    if not matches:
        print("No matching contacts found.")
    else:
        print(f"\nFound {len(matches)} matching contact(s):")
        for contact in matches:
            print(
                f"Name: {contact['name']} | Phone: {contact['phone']} | "
                f"Email: {contact['email']} | City: {contact['city']}"
            )


def update_contact(contact_list):
    target_name = input("Enter exact contact name to update: ").strip().lower()
    for contact in contact_list:
        if contact["name"].lower() == target_name:
            new_phone = input(f"Enter new phone (blank to keep {contact['phone']}): ").strip()
            new_email = input(f"Enter new email (blank to keep {contact['email']}): ").strip().lower()
            new_city = input(f"Enter new city (blank to keep {contact['city']}): ").strip().title()

            updates = {"updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            if new_phone:
                updates["phone"] = new_phone
            if new_email:
                updates["email"] = new_email
            if new_city:
                updates["city"] = new_city

            contact.update(updates)
            print(f"Contact '{contact['name']}' updated successfully.")
            return
    print("Contact not found.")


def delete_contact(contact_list):
    target_name = input("Enter exact contact name to delete: ").strip().lower()
    for index, contact in enumerate(contact_list):
        if contact["name"].lower() == target_name:
            removed = contact_list.pop(index)
            print(f"Deleted contact '{removed['name']}'.")
            return
    print("Contact not found.")


def show_city_summary(contact_list):
    unique_cities = {contact["city"] for contact in contact_list}
    city_counts = {
        city: sum(1 for c in contact_list if c["city"] == city)
        for city in sorted(unique_cities)
    }
    print(f"\nUnique Cities ({len(unique_cities)}): {sorted(unique_cities)}")
    for city_name, count in city_counts.items():
        print(f"  {city_name}: {count} contact(s)")


contacts = []

while True:
    print("\n--- Contact Book Menu ---")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. City Summary")
    print("7. Exit")

    choice = input("Select an option (1-7): ").strip()

    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        display_contacts(contacts)
    elif choice == "3":
        search_contacts(contacts)
    elif choice == "4":
        update_contact(contacts)
    elif choice == "5":
        delete_contact(contacts)
    elif choice == "6":
        show_city_summary(contacts)
    elif choice == "7":
        print("Exiting Contact Book.")
        break
    else:
        print("Invalid choice. Please choose between 1 and 7.")
