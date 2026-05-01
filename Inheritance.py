# Class induk
class Kuliner:
    def __init__(self, nama, harga):
        self.nama = nama
        self.harga = harga

    def info(self):
        print(f"Nama: {self.nama}, Harga: {self.harga}")


# Turunan 1
class Makanan(Kuliner):
    def __init__(self, nama, harga, jenis):
        super().__init__(nama, harga)
        self.jenis = jenis


# Turunan 2
class Minuman(Kuliner):
    def __init__(self, nama, harga, dingin):
        super().__init__(nama, harga)
        self.dingin = dingin


# Object
m1 = Makanan("Bakso", 15000, "Berkuah")
m2 = Minuman("Es Teh", 5000, True)

m1.info()
m2.info()