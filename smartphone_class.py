# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def power_on(self):
        print(f"{self.brand} {self.model} is powering on...")

# Child class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.__storage = storage        # 🔒 Encapsulated attribute
        self.battery = battery

    def get_storage(self):
        return self.__storage

    def make_call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")

    def install_app(self, app):
        print(f"📲 Installing {app} on {self.brand} {self.model}...")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", "5000mAh")
phone2 = Smartphone("Apple", "iPhone 15", "512GB", "4200mAh")

# Using methods
phone1.power_on()
phone1.make_call("+254718028807")
phone1.install_app("WhatsApp")
print(f"Storage: {phone1.get_storage()}")
