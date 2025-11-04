class Kendaraan:
    def __init__(self, merk, kecepatan):
        self.merk = merk
        self.kecepatan = kecepatan

    def info(self):
        return f"Kendaraan dengan merk {self.merk}."

class Mobil(Kendaraan):
    def info(self):
        return f"Mobil {self.merk} melaju {self.kecepatan} km/jam."

class Motor(Kendaraan):
    def info(self):
        return f"Motor {self.merk} melaju {self.kecepatan} km/jam."

mobil_saya = Mobil("Toyota", 120)
motor_saya = Motor("Honda", 80)

print("Contoh 1:")
print(mobil_saya.info())

print("\nContoh 2:")
print(motor_saya.info())