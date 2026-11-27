
from equipment import Equipment, Laptop, ArduinoKit, Loan
from datetime import date, timedelta

equipment_list = []
loan_list = []

def display_menu():
    print("\n----LAB EQUIPMENT LOANS----")
    print("----------------------------")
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

def borrow_equipment():
    equipment_id = input("Enter equipment ID to borrow: ")

    for item in equipment_list:
        if item.get_id() == equipment_id:

            if not item.is_available():
                print("Equipment is already borrowed.")
                return

            borrower = input("Enter borrower name: ")

            if not borrower.strip():
                print("Borrower name cannot be empty.")
                return

            today = date.today()
            due_date = today + timedelta(days=7)

            loan_id = "L" + str(len(loan_list) + 1)

            loan = Loan(
                loan_id,
                equipment_id,
                borrower,
                str(today),
                str(due_date)
            )

            item.mark_borrowed()
            loan_list.append(loan)

            print("Equipment borrowed successfully!")
            print("Loan ID:", loan_id)
            print("Due date:", due_date)
            return

    print("Equipment not found.")

def return_equipment():
    equipment_id = input("Enter equipment ID to return: ")

    for item in equipment_list:
        if item.get_id() == equipment_id:

            if item.is_available():
                print("This equipment is not currently borrowed.")
                return

            for loan in loan_list:
                if (loan.get_equipment_id() == equipment_id
                        and loan.get_return_date() == ""):

                    return_date = str(date.today())

                    loan.return_item(return_date)
                    item.mark_returned()

                    print("Equipment returned successfully!")
                    return

    print("No active loan found for this equipment.")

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
            borrow_equipment()
        elif choice == "6":
            return_equipment()
        elif choice == "7":
            print("View Overdue Loans selected.")
        elif choice == "8":
            print("bye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()