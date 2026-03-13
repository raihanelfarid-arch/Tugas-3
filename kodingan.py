# =========================
# CLASS RESTAURANT
# =========================

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0   # nilai default

    def describe_restaurant(self):
        print("Nama Restoran:", self.restaurant_name)
        print("Jenis Masakan:", self.cuisine_type)

    def open_restaurant(self):
        print(f"Restoran {self.restaurant_name} sedang buka.")

    def increment_number_served(self, jumlah):
        self.number_served += jumlah

    def set_number_served(self):
        print("Jumlah pelanggan yang telah dilayani :", self.number_served)
        print("---------------------------")
   

restoran1 = Restaurant("Sate Khas Bg Rey", "Sate")
restoran2 = Restaurant("Nasi Padang Kita", "Nasi Padang")
restoran3 = Restaurant("Ayam Geprek Nagih", "Ayam geprek")
print("--------------------------")

restoran1.describe_restaurant()
restoran1.open_restaurant() 
restoran1.increment_number_served(50)
restoran1.set_number_served()

restoran2.describe_restaurant()
restoran2.open_restaurant()
restoran2.increment_number_served(100)
restoran2.set_number_served()

restoran3.describe_restaurant()
restoran3.open_restaurant()
restoran3.increment_number_served(200)
restoran3.set_number_served()

# =========================
# CLASS USER
# =========================

class User:
    def __init__(self, first_name, last_name, email):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.login_attempts = 0   # nilai default

    def describe_user(self):
        print("Nama Depan:", self.first_name)
        print("Nama Belakang:", self.last_name)
        print("Email:", self.email)

    def greet_user(self):
        print(f"Halo {self.first_name} {self.last_name}, selamat datang!")

    def increment_login_attempts(self):
        self.login_attempts += 1
        print(f"Jumlah login: {self.login_attempts}")

    def reset_login_attempts(self):
        self.login_attempts = 0
        print("Jumlah login telah direset.")
        print("---------------------------")

user1 = User("Raihan", "Elfarid", "raihan.elfarid@gmail.com")
user2 = User("Alya", "Putri", "alya.putri@gmail.com")

user1.greet_user()
user1.describe_user()
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.reset_login_attempts()

user2.greet_user()
user2.describe_user()
user2.increment_login_attempts()
user2.increment_login_attempts()
user2.reset_login_attempts()


