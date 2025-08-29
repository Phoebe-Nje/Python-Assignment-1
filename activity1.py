# Activity 1: Design Your Own Class

# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def phone_info(self):
        return f"{self.brand} {self.model} - {self.storage}GB Storage, {self.battery}mAh Battery"

    def charge(self, amount):
        self.battery += amount
        return f"Battery charged. Current battery: {self.battery}mAh"


# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    def phone_info(self):
        return f"{self.brand} {self.model} - {self.storage}GB Storage, {self.battery}mAh Battery, Cooling: {self.cooling_system}"

    def game_mode(self):
        return f"{self.model} is now in gaming mode with {self.cooling_system} cooling!"


# Example objects
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 5000)
gaming_phone = GamingPhone("Asus", "ROG Phone 8", 512, 6000, "Liquid Cooling")

print(phone1.phone_info())
print(phone1.charge(200))
print(gaming_phone.phone_info())
print(gaming_phone.game_mode())
