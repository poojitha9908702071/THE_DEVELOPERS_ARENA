contacts = {}

def add_contact(name, phone):
    contacts[name] = phone
    print("Contact saved!")

def search_contact(name):
    if name in contacts:
        print(name, "→", contacts[name])
    else:
        print("Contact not found!")

def show_contacts():
    print("\n--- Contact List ---")
    for name, phone in contacts.items():
        print(name, "→", phone)

# Sample Usage
add_contact("Poojitha", "9876543210")
add_contact("Anu", "9123456780")
search_contact("Anu")
show_contacts()
