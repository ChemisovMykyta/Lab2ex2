class Parcel:
    BASE_TARIFF = 18.0

    def __init__(self, parcel_id: int, destination: str, weight: float):
        self.parcel_id = parcel_id
        self._destination = destination
        self.__weight = None
        self.weight = weight

    @property
    def weight(self) -> float:
        return self.__weight

    @weight.setter
    def weight(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError(f"Type Error: Weight must be a number (int or float). Got: {type(value).__name__}")
        
        if value <= 0:
            raise ValueError(f"Value Error: Weight must be strictly greater than 0. Got: {value}")
        
        self.__weight = float(value)

    @property
    def delivery_cost(self) -> float:
        return round(self.__weight * self.BASE_TARIFF, 2)


def main():
    print("--- Controlled Access Demonstration (Variant 18) ---")

    print("1. Creating a parcel with valid data (weight 10.5 kg):")
    p1 = Parcel(parcel_id=101, destination="Kyiv", weight=10.5)
    print(f"Parcel created. Weight: {p1.weight} kg, Destination: {p1._destination}")
    print(f"Calculated delivery cost (weight * {Parcel.BASE_TARIFF}): {p1.delivery_cost} UAH\n")

    print("2. Changing weight via setter to 18.0 kg (Variant 18):")
    p1.weight = 18.0
    print(f"New weight: {p1.weight} kg")
    print(f"Updated delivery cost: {p1.delivery_cost} UAH\n")

    print("3. Attempting to set weight as a string ('heavy'):")
    try:
        p1.weight = "heavy"
    except TypeError as e:
        print(f"Intercepted exception: {e}\n")

    print("4. Attempting to set negative weight (-5.0):")
    try:
        p1.weight = -5.0
    except ValueError as e:
        print(f"Intercepted exception: {e}\n")

    print("5. Attempting direct access to p1.__weight:")
    try:
        print(p1.__weight)
    except AttributeError as e:
        print(f"Intercepted exception: {e}\n")

    print("6. Accessing private attribute via Name Mangling (_ClassName__attr):")
    mangled_value = p1._Parcel__weight
    print(f"Value extracted via p1._Parcel__weight: {mangled_value} kg")


if __name__ == "__main__":
    main()