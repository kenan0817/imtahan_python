# # class Person:
# #     def __init__(self,name,age):
# #         self.name=name
# #         self.age=age
# #     def introduce(self):
# #         print(f"Salam,menim adim {self.name}-dir,{self.age} yasim var.")

# # p1=Person("Kenan",26)
# # p2=Person("Aysel",22)

# # p1.introduce()
# # p2.introduce()

# # class Person():
# #     species="Homo sapiens"
# #     def __init__(self,name,age):
# #         self.name=name
# #         self.age=age
# #     def introduce(self):
# #         return f"Salam, men {self.name}, {self.age} yasim var."

# # person1=Person(input("Adinizi daxil edin:"),int(input("Yasinizi daxil edin:")))

# # print(person1.introduce())

# # class Soldier:
# #     health=100
# #     uniform_color="blue"
# # soldier1=Soldier()
# # soldier2=Soldier()
# # Soldier.uniform_color="green"

# # from pickle import FALSE

# # *******************************************************************************************************

# # class Lamp:
# #     def __init__(self,color):
# #         self.color=color
# #         self.is_on=False

# #     def turn_on(self):
# #         self.is_on=True
# #         print(f"{self.color} lampa yandi")
# #     def turn_off(self):
# #         self.is_on=False
# #         print(f"{self.color} lampa sondu")
# # white_lamp=Lamp("ag")
# # blue_lamp=Lamp("mavi")
# # white_lamp.turn_on()
# # blue_lamp.turn_on()
# # white_lamp.turn_off()
# # *******************************************************************************************************


# # class Heyvan():
# #     def ses_cixart(self):
# #         print("Heyvan sesi cixarir!")

# # it=Heyvan()
# # it.ses_cixart()
# # pisik=Heyvan()
# # pisik.ses_cixart()


# # *******************************************************************************************************

# # class Tort:
# #     def __init__(self,reng,olcu):
# #         self.reng=reng
# #         self.olcu=olcu
# #     def bisir(self):
# #         print(f"{self.reng} rengli,{self.olcu} olculu tort bisirilir..")

# # qirmizi_tort=Tort("qirmizi","boyuk")
# # qirmizi_tort.bisir()


# # *******************************************************************************************************

# # class Person:
# #     def __init__(self,name,age):
# #         self.name=name
# #         self.age=age
        
# #     def greet(self):
# #         return f"Salam, men {self.name}, Men {self.age} yasindayam!"
    
# # person1=Person("Kenan",26)
# # print(person1.greet())


# # *******************************************************************************************************

# # class Car:
# #     def __init__(self,brand,year):
# #         self.brand=brand
# #         self.year=year
    
# #     def info(self):
# #         return f"Bu avtomobil {self.brand} markalidir ve {self.year}-ci ilde istehsal olunub."
# # car1=Car("Toyota",2006)
# # print(car1.info())


# # *******************************************************************************************************

# # class Book:
# #     def __init__(self,title,author,year):
# #         self.title=title
# #         self.author=author
# #         self.year=year
# #     def description(self):
# #         return f"Kitabin adi: {self.title}, Muellif: {self.author}, Nesr ili: {self.year}"
# # book1=Book("Sefiller","Viktor Huqo",1987)
# # book1.year=2000
# # print(book1.description())



# # *******************************************************************************************************
# # class Movie:
# #     def __init__(self,title,director,year,rating):
# #         self.title=title
# #         self.director=director
# #         self.year=year
# #         self.rating=rating
    
# #     def description(self):
# #         return f"Filmin adi: {self.title}, Rejissor: {self.director}, Cixis ili: {self.year}, Qiymet: {self.rating}/10"

# # film1=Movie(title=input("Filmin adini qeyd edin:"),director=input("Muellifin adini qeyd edin:"),year=int(input("Filmin ilini qeyd edin:")),rating=int(input("Filmin reytinqini qeyd edin(1/10):")))

# # print(film1.description())

# # *******************************************************************************************************


# class Car:
#     def __init__(self,brand,model,year,mileage):
#         self.brand=brand
#         self.model=model
#         self.year=year
#         self.mileage=mileage
#     def description(self):
#         return f"Avtomobil: {self.brand} {self.model}, Istehsal ili: {self.year}, Kilometraj: {self.mileage} km"
    
#     def update_mileage(self):
#         while True:
#             new_mileage = int(input("Avtomobilin yeni kilometrajini qeyd edin: "))
            
#             if new_mileage <= self.mileage:  # Səhv daxil edilmə
#                 print("Xeta: Yeni kilometraj kohne kilometrajdan az ola bilmez! Yenidən cəhd edin.")
#                 continue  # Yenidən soruşmaq üçün dövrün əvvəlinə qayıt
            
#             self.mileage = new_mileage  # Düzgün daxil edilmə
#             print(f"Yeni kilometraj elave olundu: {self.mileage} km")
#             break  # Dövrdən çıx
            
# print("\nAvtomobilin ilkin melumatlari")
# car1=Car("BMW","E60",2006,12500)
# print(car1.description())

# new_mileage=int(input("Avtomobilin yeni kilometrajini qeyd edin:"))
# car1.update_mileage(new_mileage)

# print("\nAvtomobilin yeni melumatlari:")
# print(car1.description())





# class Car:
#     def __init__(self, brand, model, year, mileage):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.mileage = mileage

#     def description(self):
#         return f"Avtomobil: {self.brand} {self.model}, Istehsal ili: {self.year}, Kilometraj: {self.mileage} km"

#     def update_mileage(self):
#         while True:
#             new_mileage = int(input("Avtomobilin yeni kilometrajini qeyd edin: "))
            
#             if new_mileage <= self.mileage:  # Səhv daxil edilmə
#                 print("Xeta: Yeni kilometraj kohne kilometrajdan az ola bilmez! Yenidən cəhd edin.")
#                 continue  # Yenidən soruşmaq üçün dövrün əvvəlinə qayıt
            
#             self.mileage = new_mileage  # Düzgün daxil edilmə
#             print(f"Yeni kilometraj elave olundu: {self.mileage} km")
#             break  # Dövrdən çıx

# # Obyekt yaradılır
# car1 = Car("BMW", "E60", 2006, 12500)

# print("\nAvtomobilin ilkin melumatlari:")
# print(car1.description())

# # Yeniləmə metodu çağırılır
# car1.update_mileage()  # Parametr göndərmə, input metoddadır

# print("\nAvtomobilin yeni melumatlari:")
# print(car1.description())

# class Animal:
#     def __init__(self,name,species,sound):
#         self.name=name
#         self.species=species
#         self.sound=sound
#     def make_sound(self):
#         return f"Men {self.name}, {self.species}-am ve sesim bele {self.sound} cixir"
# animal1=Animal("Wolf","Qurd","Auuuuu")
# print(animal1.make_sound())


# class Animal:
#     def __init__(self,name,species,sound):
#         self.name=name
#         self.species=species
#         self.sound=sound
#     def make_sound(self):
#         return f"Bu {self.name}-dir,{self.species} neslindendir ve {self.sound} sesini cixarir"
# animal1=Animal("Canavar","Qurd","Auuuuuuuu")
# print(animal1.make_sound())

# class BancAccount:
#     def __init__(self,owner,balance):
#         self.owner=owner
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance+=amount
#         print(f"{amount} AZn hesbainiza elave olundu.Yeni balans: {self.balance}")
#     def withdraw(self,amount):
#         if amount > self.balance:
#             print("Xeta: Balansdan cox pul ceke bilmezsiniz!")
#         else:
#             self.balance-=amount
#             print(f"{amount} AZN hesabinizdan cixarildi.Yeni balans: {self.balance}")
# owner_name=input("Hesab sahibi adini daxil edin:")
# inital_balance=int(input("Ilkin balansi daxil edin:"))

# account=BancAccount(owner_name,inital_balance)

# account.deposit(int(input("Hesaba elave etmek istediyiniz meblegi daxil edin:")))
# account.withdraw(int(input("Hesabdan çıxarmaq istədiyiniz məbləği daxil edin: ")))

# class Student:
#     def __init__(self,name,surname,age):
#         self.name=name
#         self.surname=surname
#         self.age=age
#     def introduce(self):
#         return f"Menim adim {self.name}, soyadim {self.surname}, yasim {self.age}"
# student1=Student("Kenan","Butdayev",26)
# student2=Student("Aysel","Memmedova",24)
# print(student1.introduce())
# print(student2.introduce())
