class User:
    def __init__(self, username, password):
        self.username = username
        self.__password = password  # private

    def cek_password(self, input_pw):
        if input_pw == self.__password:
            print("Login berhasil")
        else:
            print("Password salah")


# Object
u = User("ridho", "12345")

# Tidak bisa akses langsung
# print(u.__password) ❌

# Harus lewat method
u.cek_password("12345")
u.cek_password("00000")