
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

