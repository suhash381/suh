import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

  import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nr c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
r c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
All Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
t.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip()
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"]r c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
r c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
 == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
import json
import os

class Contact:
    """Represents a single contact entry."""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name.strip(r c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
)
        self.phone = phone.strip()
        self.email = email.strip()

    def to_dict(self):
        """Convert contact to dictionary for JSON storage."""
        return {"name": self.name, "phone": self.phone, "email": self.email}


class ContactManager:
    """Manages a list of contacts with file persistence."""
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = []
        self.load_contacts()

    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read contacts file. Starting fresh.")
                self.contacts = []
        else:
            self.contacts = []

    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.contacts, file, indent=4)
        except IOError:
            print("Error: Could not save contacts.")

    def add_contact(self, contact: Contact):
        """Add a new contact if it doesn't already exist."""
        if any(c["phone"] == contact.phone for c in self.contacts):
            print("Contact with this phone number already exists.")
            return
        self.contacts.append(contact.to_dict())
        self.save_contacts()
        print(f"Contact '{contact.name}' added successfully.")

    def search_contact(self, keyword: str):
        """Search for contacts by name or phone."""
        results = [
            c for c in self.contacts
            if keyword.lower() in c["name"].lower() or keyword in c["phone"]
        ]
        return results

    def list_contacts(self):
        """List all contacts."""
        return self.contacts


def main():
    manager = ContactManager()

    while True:
        print("\n--- Contact Manager ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. List All Contacts")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter name: ").strip()
            phone = input("Enter phone: ").strip()
            email = input("Enter email: ").strip()

            if not name or not phone:
                print("Name and phone are required.")
                continue

            contact = Contact(name, phone, email)
            manager.add_contact(contact)

        elif choice == "2":
            keyword = input("Enter name or phone to search: ").strip()
            results = manager.search_contact(keyword)
            if results:
                print("\nSearch Results:")
                for c in results:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts found.")

        elif choice == "3":
            contacts = manager.list_contacts()
            if contacts:
                print("\nAll Contacts:")
                for c in contacts:
                    print(f"{c['name']} - {c['phone']} - {c['email']}")
            else:
                print("No contacts available.")

        elif choice == "4":
            print("Exiting Contact Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

