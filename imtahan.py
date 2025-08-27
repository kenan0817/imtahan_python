# 📘 Nəzəri suallar (10 sual)
# ===============================================================================================
# 1.  Python-da list və tuple arasındakı fərqi izah et.   
# list ve tuplenin esas ferqi listin deyisdirile bilen olmasi ancaq tuple-nin deyisdirle bilen olmamasidir,Listde yaradildiqdan sonra silme,elave etme,guncelleme vermek olar,amma ki tuple-ni sonradan deyisdirmek olmur
# ============================
# 2.  dictionary comprehension nədir və hansı hallarda istifadə olunur?
# dictionary comprehension lambda funksiyasi kimi dictionarynin daha kompakt ve daha qisadilmis formasidir.emeliyyatlar daha qisa kodlar ile etmek mumkundur
# nums=[1,2,3,4,8,9,12,14]
# dict_comp={num:num**2 for num in nums if num%2==0}
# print(dict_comp)
# =========================================
# 3.  set verilənlər strukturunun əsas xüsusiyyəti nədir?   bu movzunu unutmusam,yeniden tekrar edecem---
# ===========================================================================================
# 4.  scope nədir və local, global dəyişənlər arasındakı fərqi misalla
#     izah et.
# funksiya daxilinde yazilan deyisen local scope adlanir
# def my_function():
#     name="Kenan"
#     print(f"Senin adin {name}-dir")
# my_function()
# funksiyadan kenarda yazilan deyisen ise qlobal funksiyadir:
# name="Kenan"
# def my_function():
#     name="Leman"
#     print(f"Senin adin {name}-dir")
# my_function()
# print(name)
# # ==============================================================================================
# 5.  lambda function nədir və adi funksiya ilə fərqi nədən ibarətdir?
# funksiya tekrar tekrar kodlari tekrarlamamaq ucun yazilan kod blokudur.Lambda ise funksiyanin daha da qisa ve asanlasdirilmis formasidir
# ===============================================
# 6.  OOP-da inheritance (irsiyyət) nə deməkdir?
# OOP de inheritence class-dan yaranmaq demekdir.Meselen Person class-dan soldier,doctor objectleri irsiyyet alaraq yarada bilirik
# ===================================
# 7.  super() funksiyasının istifadəsini qısaca izah et.
# super() funksiyasi esas klassdan irsiyyet ile klasslarin bu funksiya komeyi ile esas klassin atributlarini,metodlarini almaga komek edir
# ====================================================
# 8.  Encapsulation nədir və proqramlaşdırmada nə üçün istifadə olunur?
# Encapsulation OOP nin en esas prinsiplerinden birisidir.Bele ki encapsulation class-in daxili melumatlarinin xaric-
# den gorunmemesi ucundur,Meselen bank hesablari,Istifadecinin bank melumati,hesabi,shexsi melumatlari xaricden gorun-
# memelidir.Encapsulation bunun ucundur.
# =========================================================================
# 9.  Python-da built-in functions-lara misal gətir (ən azı 5 dənə).
# a=-12
# print(abs(a))
# number=1.5
# print("Number is:",bool(number))
# print(chr(97))
# ededler=[1,2,3,4,0]
# print(all(ededler))
# False qaytaracaq,cunki 0 False-dir
# reqemler=[1,25,-14,68,25]
# max_reqem=max(reqemler)
# print(max_reqem)
# name=input("Adinizi daxil edin:")
# print(name)
# print("Yeniden xos geldin",name)
# =======================================================================

# 10. file handling zamanı with open(...) as f: istifadəsinin üstünlüyü
#     nədədir?

# 💻 Praktiki suallar (10 sual)

# 11. İstifadəçidən 5 ədəd rəqəm daxil etməsini istə və onların
#     kvadratlarını bir list comprehension ilə qaytar.
# ====================================================================
# 12. Bir string verilib: "Hello World". Bu string-i kiçik hərflərə çevir
#     və boşluqları sil.
# name="Hello World"
# print(name.upper())
# ======================================================================

# 13. Bir tuple-də neçə element olduğunu göstərən proqram yaz.
# ======================================================================
# 14. Aşağıdakı dictionary-dən yalnız açarları çap edən kod yaz: data =
    # {“name”: “Ali”, “age”: 20, “city”: “Baku”}
# data = {"name":"Ali","age":20,"city":"Baku"}
# print(data.keys())

# =====================================================================
# 15. Recursive function ilə verilən ədədin faktorialını tap.

# 16. Bir fayl (text.txt) aç və içinə "Python imtahan sualıdır" mətnini
#     yaz.

# 17. random modulundan istifadə edərək 1 ilə 100 arasında 5 təsadüfi ədəd
#     seç.
# ==============================================================================
# 18. Bir class yaz: Car. Bu class-da brand və year atributları olsun.
#     Obyekt yaradıb ekranda məlumatları göstər.

# class Car:
#     def __init__(self,brand,year):
#         self.brand=brand
#         self.year=year
#     def masin(self):
#         return f"Masinin brendi: {self.brand}, Istehsal ili: {self.year}"
# car1=Car("BMW",2018)
# print(car1.masin())
# =========================================================================

# 19. Inheritance nümunəsi yaz: Animal class-ından miras alan Dog class-ı.
# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def animal_name(self):
#         return f"Bu heyvan {self.name}-dir"
# animal1=Animal("Dog")
# print(animal1.animal_name())

# =========================================================================

# 20. Bir list verilib: [10, 20, 30, 40]. Bu list-in elementlərini tərsinə
#     çevir ([::-1] istifadə etmədən).

# my_list = [10,20,30,40]
# print(f"Orginal list:",my_list)

# my_list.reverse()

# print(f"Tersine cevrilmis list:",my_list)
# =========================================================================
