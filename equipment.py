
class Equipment:
    def __init__(self, equipment_id, name):
        self.__equipment_id = equipment_id
        self.__name = name
        self.__available = True

    def get_id(self):
        return self.__equipment_id

    def get_name(self):
        return self.__name

    def is_available(self):
        return self.__available

    def set_name(self, name):
        if name.strip():
            self.__name = name
            return True
        return False

    def mark_borrowed(self):
        if self.__available:
            self.__available = False
            return True
        return False

    def mark_returned(self):
        if not self.__available:
            self.__available = True
            return True
        return False

    def get_details(self):
        return ""

    def display_details(self):
        status = "Available" if self.__available else "Borrowed"
        return f"{self.__equipment_id} | {self.__name} | {status}"

class Laptop(Equipment):
    def __init__(self, equipment_id, name, operating_system):
        super().__init__(equipment_id, name)
        self.__operating_system = operating_system

    def get_details(self):
        return self.__operating_system

    def display_details(self):
        return super().display_details() + " | OS: " + self.__operating_system

class ArduinoKit(Equipment):
    def __init__(self, equipment_id, name, components):
        super().__init__(equipment_id, name)
        self.__components = components

    def get_details(self):
        return self.__components

    def display_details(self):
        return super().display_details() + " | Components: " + self.__components

class Loan:
    def __init__(self, loan_id, equipment_id, borrower, loan_date, due_date):
        self.__loan_id = loan_id
        self.__equipment_id = equipment_id
        self.__borrower = borrower
        self.__loan_date = loan_date
        self.__due_date = due_date
        self.__return_date = ""

    def get_id(self):
        return self.__loan_id

    def get_equipment_id(self):
        return self.__equipment_id

    def get_borrower(self):
        return self.__borrower

    def get_loan_date(self):
        return self.__loan_date

    def get_due_date(self):
        return self.__due_date

    def get_return_date(self):
        return self.__return_date

    def return_item(self, return_date):
        self.__return_date = return_date

    def is_overdue(self, today):
        return self.__return_date == "" and self.__due_date < today