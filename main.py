
from equipment import Equipment, Laptop, ArduinoKit, Loan


equipment_list = []
loan_list = []


def display_menu():
    print("\n----LAB EQUIPMENT LOANS----")
    print ("----------------------------")
    print("1. Add Equipment")
    print("2. View Equipment")
    print("3. Search Equipment")
    print("4. Update Equipment")
    print("5. Borrow Equipment")
    print("6. Return Equipment")
    print("7. View Overdue Loans")
    print("8. Exit")
    print("----------------------------")


def add_equipment():
    print("\n1. Laptop")
    print("2. Arduino Kit")

    choice = input("Select equipment type: ")
    equipment_id = input("Enter equipment ID: ")

    for item in equipment_list:
        if item.get_id() == equipment_id:
            print("Equipment ID already exists.")
            return

    name = input("Enter equipment name: ")

    if not equipment_id.strip() or not name.strip():
        print("ID and name cannot be empty.")
        return

    if choice == "1":
        operating_system = input("Enter operating system: ")

        if not operating_system.strip():
            print("Operating system cannot be empty.")
            return

        item = Laptop(equipment_id, name, operating_system)

    elif choice == "2":
        components = input("Enter components: ")

        if not components.strip():
            print("Components cannot be empty.")
            return

        item = ArduinoKit(equipment_id, name, components)

    else:
        print("Invalid equipment type.")
        return

    equipment_list.append(item)
    print("Equipment added successfully!")


def view_equipment():
    if not equipment_list:
        print("No equipment registered.")
        return

    print("\n===== EQUIPMENT LIST =====")

    for item in equipment_list:
        print(item.display_details())


def search_equipment():
    equipment_id = input("Enter equipment ID to search: ")

    for item in equipment_list:
        if item.get_id() == equipment_id:
            print("\nEquipment found:")
            print(item.display_details())
            return

    print("Equipment not found.")


def update_equipment():
    equipment_id = input("Enter equipment ID to update: ")

    for item in equipment_list:
        if item.get_id() == equipment_id:
            new_name = input("Enter new equipment name: ")

            if item.set_name(new_name):
                print("Equipment updated successfully!")
            else:
                print("Name cannot be empty.")

            return

    print("Equipment not found.")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            add_equipment()
        elif choice == "2":
            view_equipment()
        elif choice == "3":
            search_equipment()
        elif choice == "4":
            update_equipment()
        elif choice == "5":
            print("Borrow Equipment selected.")
        elif choice == "6":
            print("Return Equipment selected.")
        elif choice == "7":
            print("View Overdue Loans selected.")
        elif choice == "8":
            print("bye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
