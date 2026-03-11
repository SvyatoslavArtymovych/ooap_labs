from abc import ABC, abstractmethod


class IAddress(ABC):
    @abstractmethod
    def set_address(
        self, country: str, city: str, street: str, house: str, apartment: str = ""
    ):
        pass

    @abstractmethod
    def change_city(self, new_city: str):
        pass

    @abstractmethod
    def change_street(self, new_street: str):
        pass

    @abstractmethod
    def get_full_address(self) -> str:
        pass


class INotebook(ABC):
    @abstractmethod
    def add_record(self, record):
        pass

    @abstractmethod
    def show_all(self):
        pass

    @abstractmethod
    def find_by_name(self, name: str):
        pass


class Address(IAddress):
    def __init__(
        self, country: str, city: str, street: str, house: str, apartment: str = ""
    ):
        self.country = country
        self.city = city
        self.street = street
        self.house = house
        self.apartment = apartment

    def set_address(
        self, country: str, city: str, street: str, house: str, apartment: str = ""
    ):
        self.country = country
        self.city = city
        self.street = street
        self.house = house
        self.apartment = apartment

    def change_city(self, new_city: str):
        self.city = new_city

    def change_street(self, new_street: str):
        self.street = new_street

    def get_full_address(self) -> str:
        address = (
            f"{self.country}, м. {self.city}, вул. {self.street}, буд. {self.house}"
        )
        if self.apartment:
            address += f", кв. {self.apartment}"
        return address


class PersonRecord:
    def __init__(self, full_name: str, phone: str, email: str, address: Address):
        self.full_name = full_name
        self.phone = phone
        self.email = email
        self.address = address

    def change_address(
        self, country: str, city: str, street: str, house: str, apartment: str = ""
    ):
        self.address.set_address(country, city, street, house, apartment)

    def change_city(self, new_city: str):
        self.address.change_city(new_city)

    def change_street(self, new_street: str):
        self.address.change_street(new_street)

    def get_address(self) -> str:
        return self.address.get_full_address()

    def show_info(self):
        print(f"ПІБ: {self.full_name}")
        print(f"Телефон: {self.phone}")
        print(f"Email: {self.email}")
        print(f"Адреса: {self.get_address()}")


class Notebook(INotebook):
    def __init__(self):
        self.records = []

    def add_record(self, record: PersonRecord):
        self.records.append(record)

    def show_all(self):
        if not self.records:
            print("Записна книжка порожня.")
            return

        print("\nУсі записи:")
        for record in self.records:
            record.show_info()

    def find_by_name(self, name: str):
        found = [
            record
            for record in self.records
            if name.lower() in record.full_name.lower()
        ]

        if not found:
            print(f"Записи для імені '{name}' не знайдено.")
            return

        print(f"\nЗнайдені записи для '{name}':")
        for record in found:
            record.show_info()


def main():
    notebook = Notebook()

    addr1 = Address("Україна", "Львів", "Шевченка", "10", "5")
    addr2 = Address("Україна", "Київ", "Хрещатик", "25")

    person1 = PersonRecord("Іван Петренко", "+380671112233", "ivan@gmail.com", addr1)
    person2 = PersonRecord("Марія Коваль", "+380931234567", "maria@gmail.com", addr2)

    notebook.add_record(person1)
    notebook.add_record(person2)

    notebook.show_all()

    print("\nЗміна адреси першої особи:")
    person1.change_city("Дрогобич")
    person1.change_street("Франка")
    person1.show_info()

    notebook.find_by_name("Марія")


if __name__ == "__main__":
    main()
