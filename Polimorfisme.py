class DiskonKuliner:
    def hitung(self, harga):
        return harga * 0.9   # diskon 10%


class PajakKuliner:
    def hitung(self, harga):
        return harga * 1.1   # pajak 10%


class TanpaDiskon:
    def hitung(self, harga):
        return harga


# Fungsi polimorfisme
def proses_harga(obj, harga):
    print("Total:", obj.hitung(harga))


# Object berbeda tapi method sama
d = DiskonKuliner()
p = PajakKuliner()
t = TanpaDiskon()

proses_harga(d, 10000)
proses_harga(p, 10000)
proses_harga(t, 10000)