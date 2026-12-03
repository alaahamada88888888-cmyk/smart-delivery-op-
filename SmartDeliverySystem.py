# =====================================================
# Smart Delivery Management System  (OOP Assignment 01)
# =====================================================
import copy


# =====================================================
# Classes
# =====================================================

# ---------- 1) DeliveryAddress ----------
class DeliveryAddress:
    """Holds a delivery address: city, street and building number."""

    def __init__(self, city, street, building_number):
        self.city = city                        # string
        self.street = street                    # string
        self.building_number = building_number  # int

    def get_full_address(self):
        """Returns the complete address as one string."""
        return f"{self.building_number} {self.street}, {self.city}"

    def copy(self):
        """Returns an independent copy (like copying a struct/value)."""
        return copy.copy(self)


# ---------- 2) Shipment ----------
class Shipment:
    """A shipment with encapsulated (private) fields and validation."""

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.description = description          # uses the validated setter
        self.weight = weight                    # uses the validated setter
        self.__delivery_fee = 0
        self.__set_delivery_fee(delivery_fee)   # uses the private setter
        self.destination = destination

    # --- TrackingCode: read-only from outside ---
    @property
    def tracking_code(self):
        return self.__tracking_code

    # --- Description: read/write with validation ---
    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty.")
        self.__description = str(value).strip()

    # --- Weight: read/write with validation ---
    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = value

    # --- DeliveryFee: public getter, private setter ---
    @property
    def delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, value):
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = value

    # --- Destination: public read/write ---
    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        self.__destination = value

    # --- EstimatedCost: calculated property ---
    @property
    def estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    # --- Methods ---
    def update_delivery_fee(self, new_fee):
        """Updates the fee only when new_fee is greater than 0."""
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def print_shipment(self):
        """Prints all shipment information including the estimated cost."""
        print(f"Tracking Code  : {self.tracking_code}")
        print(f"Description    : {self.description}")
        print(f"Weight         : {self.weight} kg")
        print(f"Delivery Fee   : {self.delivery_fee}")
        print(f"Destination    : {self.destination.get_full_address()}")
        print(f"Estimated Cost : {self.estimated_cost}")


# ---------- 3) DeliveryCenter ----------
class DeliveryCenter:
    """Stores up to 10 shipments in a private list."""

    CAPACITY = 10

    def __init__(self):
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    def __is_valid_index(self, index):
        return isinstance(index, int) and 0 <= index < DeliveryCenter.CAPACITY

    # Indexer - getter: center[i]  (invalid index -> None)
    def __getitem__(self, index):
        if not self.__is_valid_index(index):
            return None
        return self.__shipments[index]

    # Indexer - setter: center[i] = shipment  (invalid index -> do nothing)
    def __setitem__(self, index, shipment):
        if self.__is_valid_index(index):
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        """Adds to the first free position. Returns False if center is full."""
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_by_tracking_code(self, code):
        """Returns the shipment with this tracking code, or None."""
        for shipment in self.__shipments:
            if shipment is not None and shipment.tracking_code == code:
                return shipment
        return None


# =====================================================
# Helper functions for reading input safely
# =====================================================
def read_text(message):
    while True:
        value = input(message).strip()
        if value != "":
            return value
        print("  Value cannot be empty, try again.")


def read_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("  Please enter a whole number.")


def read_positive_float(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("  Value must be greater than 0.")
        except ValueError:
            print("  Please enter a valid number.")


def read_shipment(number):
    """Reads one shipment's data from the user and returns a Shipment."""
    print(f"\n--- Shipment {number} ---")
    code = read_text("Tracking code : ")
    description = read_text("Description   : ")
    weight = read_positive_float("Weight (kg)   : ")
    fee = read_positive_float("Delivery fee  : ")
    city = read_text("City          : ")
    street = read_text("Street        : ")
    building = read_int("Building no.  : ")
    return Shipment(code, description, weight, fee,
                    DeliveryAddress(city, street, building))


# =====================================================
# main
# =====================================================
def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read three shipments, create them, add them to the center
    for i in range(1, 4):
        shipment = read_shipment(i)
        if not center.add_shipment(shipment):
            print("Delivery center is full!")

    # d. Print the three shipments using the indexer
    print("\n========== All Shipments ==========")
    for i in range(3):
        print(f"\nShipment at index {i}:")
        center[i].print_shipment()

    # e. Ask for a tracking code
    print("\n========== Search ==========")
    code = read_text("Enter a tracking code to search: ")

    # f. Print the shipment if found, otherwise "Shipment not found"
    found = center.find_by_tracking_code(code)
    if found is not None:
        print()
        found.print_shipment()
    else:
        print("Shipment not found")

    # g. Demonstrate DeliveryAddress copy behavior
    print("\n========== DeliveryAddress Copy Demo ==========")
    original = DeliveryAddress("Cairo", "Tahrir St", 10)
    duplicate = original.copy()          # copy into a second variable
    duplicate.city = "Alexandria"        # modify the copy only
    duplicate.street = "Corniche St"
    duplicate.building_number = 99
    print("Original :", original.get_full_address())
    print("Copy     :", duplicate.get_full_address())
    print("-> The original did not change (independent copy).")


if __name__ == "__main__":
    main()
