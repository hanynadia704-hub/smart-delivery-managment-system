class Address:
    def __init__(self, town, road, building_no):
        self.town = town
        self.road = road
        self.building_no = building_no

    def format_address(self):
        return f"{self.town}, {self.road}, {self.building_no}"


class Parcel:
    RATE_PER_KG = 5

    def __init__(self, reference, contents, mass, base_charge, address):
        self.__reference = reference
        self.__contents = ""
        self.contents = contents
        self.__mass = 0
        self.mass = mass
        self.__base_charge = 0
        self.base_charge = base_charge
        self.__address = None
        self.address = address

    @property
    def reference(self):
        return self.__reference

    @property
    def contents(self):
        return self.__contents

    @contents.setter
    def contents(self, value):
        if value is not None and value.strip():
            self.__contents = value
        else:
            print("Invalid parcel description")

    @property
    def mass(self):
        return self.__mass

    @mass.setter
    def mass(self, value):
        if value > 0:
            self.__mass = value
        else:
            print("Mass must be greater than zero")

    @property
    def base_charge(self):
        return self.__base_charge

    @base_charge.setter
    def base_charge(self, value):
        if value > 0:
            self.__base_charge = value
        else:
            print("Base charge must be greater than zero")

    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self, value):
        if isinstance(value, Address) and value.format_address().replace(",", "").strip():
            self.__address = value
        else:
            print("Invalid address")

    @property
    def total_charge(self):
        return self.base_charge + self.mass * self.RATE_PER_KG

    def change_base_charge(self, amount):
        if amount > 0:
            self.base_charge = amount
            print("Base charge changed.")
        else:
            print("The new charge must be positive.")

    def parcel_kind(self):
        return "Regular Parcel"

    def print_additional_info(self):
        pass

    def display(self):
        print(self.parcel_kind())
        print("Reference       :", self.reference)
        print("Contents        :", self.contents)
        print("Mass            :", self.mass, "KG")
        print("Base charge     :", self.base_charge, "EGP")
        if self.address is not None:
            print("Delivery address:", self.address.format_address())
        self.print_additional_info()
        print("Total charge    :", self.total_charge, "EGP")


class RegularParcel(Parcel):
    def parcel_kind(self):
        return "Regular Parcel"


class PriorityParcel(Parcel):
    def __init__(self, reference, contents, mass, base_charge, address, priority_charge):
        super().__init__(reference, contents, mass, base_charge, address)
        self.__priority_charge = 0
        self.priority_charge = priority_charge

    @property
    def priority_charge(self):
        return self.__priority_charge

    @priority_charge.setter
    def priority_charge(self, value):
        if value >= 0:
            self.__priority_charge = value
        else:
            print("Priority charge cannot be negative")

    @property
    def total_charge(self):
        return super().total_charge + self.priority_charge

    def parcel_kind(self):
        return "Priority Parcel"

    def print_additional_info(self):
        print("Priority charge:", self.priority_charge, "EGP")


class OverseasParcel(Parcel):
    def __init__(self, reference, contents, mass, base_charge, address, country, border_charge):
        super().__init__(reference, contents, mass, base_charge, address)
        self.__country = ""
        self.country = country
        self.__border_charge = 0
        self.border_charge = border_charge

    @property
    def country(self):
        return self.__country

    @country.setter
    def country(self, value):
        if value is not None and value.strip():
            self.__country = value
        else:
            print("Country cannot be empty")

    @property
    def border_charge(self):
        return self.__border_charge

    @border_charge.setter
    def border_charge(self, value):
        if value >= 0:
            self.__border_charge = value
        else:
            print("Border charge cannot be negative")

    @property
    def total_charge(self):
        return super().total_charge + self.border_charge

    def parcel_kind(self):
        return "Overseas Parcel"

    def print_additional_info(self):
        print("Destination country:", self.country)
        print("Border charge      :", self.border_charge, "EGP")


class DispatchOffice:
    MAX_PARCELS = 20

    def __init__(self, office_name):
        self.office_name = office_name
        self.__items = [None] * self.MAX_PARCELS

    def __getitem__(self, position):
        if 0 <= position < self.MAX_PARCELS:
            return self.__items[position]
        return None

    def __setitem__(self, position, parcel):
        if 0 <= position < self.MAX_PARCELS:
            self.__items[position] = parcel

    def register_parcel(self, parcel):
        for position in range(self.MAX_PARCELS):
            if self.__items[position] is None:
                self.__items[position] = parcel
                return True
        return False

    def cancel_parcel(self, reference):
        for position, parcel in enumerate(self.__items):
            if parcel is not None and parcel.reference == reference:
                self.__items[position] = None
                return True
        return False

    def locate_parcel(self, reference):
        for parcel in self.__items:
            if parcel is not None and parcel.reference == reference:
                return parcel
        return None

    def show_all(self):
        print("\n" + "=" * 48)
        print("Dispatch office:", self.office_name)
        print("=" * 48)
        for parcel in self.__items:
            if parcel is not None:
                parcel.display()
                print("-" * 48)


def read_nonempty(prompt):
    answer = input(prompt).strip()
    while not answer:
        print("This field cannot be empty.")
        answer = input(prompt).strip()
    return answer


def read_positive_number(prompt):
    number = float(input(prompt))
    while number <= 0:
        print("Enter a number greater than zero.")
        number = float(input(prompt))
    return number


def read_zero_or_more(prompt):
    number = float(input(prompt))
    while number < 0:
        print("Enter zero or a positive number.")
        number = float(input(prompt))
    return number


def read_address():
    print("\nAddress details")
    town = read_nonempty("Town/city: ")
    road = read_nonempty("Street: ")
    building = int(read_positive_number("Building number: "))
    return Address(town, road, building)


def read_parcel_details():
    reference = read_nonempty("Reference number: ")
    contents = read_nonempty("Parcel contents: ")
    mass = read_positive_number("Weight in KG: ")
    charge = read_positive_number("Base delivery charge: ")
    destination = read_address()
    return reference, contents, mass, charge, destination


def main():
    office = DispatchOffice(read_nonempty("Enter dispatch office name: "))

    print("\n--- Regular parcel ---")
    details = read_parcel_details()
    regular = RegularParcel(*details)

    print("\n--- Priority parcel ---")
    details = read_parcel_details()
    priority_extra = read_zero_or_more("Priority charge: ")
    priority = PriorityParcel(*details, priority_extra)

    print("\n--- Overseas parcel ---")
    details = read_parcel_details()
    country = read_nonempty("Destination country: ")
    border_charge = read_zero_or_more("Customs/border charge: ")
    overseas = OverseasParcel(*details, country, border_charge)

    for item in (regular, priority, overseas):
        if office.register_parcel(item):
            print("Parcel registered.")
        else:
            print("The office has reached its capacity.")

    office.show_all()

    wanted = input("\nEnter a reference number to search: ").strip()
    result = office.locate_parcel(wanted)
    if result is not None:
        result.display()
    else:
        print("No parcel matches that reference.")

    unwanted = input("\nEnter a reference number to cancel: ").strip()
    if office.cancel_parcel(unwanted):
        print("Parcel cancelled.")
    else:
        print("No parcel matches that reference.")

    print("\nParcels still registered:")
    office.show_all()
    input("\nPress Enter to close...")


if __name__ == "__main__":
    main()
