# def salamla():
#     print("Hello, World.It is a Python")
# salamla():

# def salamla(ad):
#     print(f"Salam {ad}, Necesiz?")
# salamla(input("Ad daxil edin:"))
# def salamla(ad):
#     print(f"Salam {ad}!Xos gelmissiniz.")
# salamla()
# salamla("Kenan")
# def topla(a,b):
#     return a+b
# netice=topla(5,3)
# print(netice)
# def faktorial(n):
#     if n==0:
#         return 1
#     else:
#         return n* faktorial(n-1)
# print(faktorial(5))

# def quvvete_yukselt(eded,quvvet=2):
#     return eded**quvvet
# print(quvvete_yukselt(3))
# def cut_eded(ededler):
#     for eded in ededler:
#         if eded%2==0:
#             print(f"{eded} cut ededdir")
#         else:
#             print(f"{eded} tek ededdir")
# cut_eded([7, 4, 9, 12, 5])

# def cut_eded(*ededler):
#     for eded in ededler:
#         if eded % 2 == 0:
#             print(f"{eded} cut ededdir")
#         else:
#             print(f"{eded} tek ededdir")
# cut_eded(4,6,8,9,1256)


# def cut_ededler():
#     ededler = input("Ədədləri vergüllə ayıraraq daxil edin: ").split(',')
#     for eded in ededler:
#         eded = int(eded.strip())
#         if eded % 2 == 0:
#             print(f"{eded} cüt ədəddir")
#         else:
#             print(f"{eded} tək ədəddir")

# # Funksiyanı çağırmaq
# cut_ededler()
# def toplama(a,b):
#     cem=a+b
#     print(f"{a}+{b}={cem}")
# toplama(4,9)
# def salamla(ad=input("Zehmet olmasa adinizi daxil edin:")):
#     print(f"Hervaxtin xeyir {ad},Xos Gelmisen!")
# salamla()

# def cem_qiymet(siyahi):
#     cem=sum(siyahi)
#     return cem
# cem_qiymet([1,2,3,4,5])
# print(cem_qiymet([1,2,3,4,5]))
# def kvadrat(eded):
#     return eded ** 2

# def cem_kvadratlar(a, b):
#     return kvadrat(a) + kvadrat(b)

# print(cem_kvadratlar(3, 4))
# def kvadrat(eded):
#     return eded ** 2

# def yoxla_cut_tek(eded):
#     if eded % 2 == 0:
#         return "cüt"
#     else:
#         return "tək"

# def proqram():
#     # İstifadəçi birdəfəlik istədiyi qədər ədəd daxil edir
#     ededler = input("Ədədləri vergüllə ayıraraq daxil edin: ").split(',')

#     for e in ededler:
#         e = int(e.strip())  # Boşluqları sil və tam ədədə çevir
#         kv = kvadrat(e)
#         tip = yoxla_cut_tek(kv)
#         print(f"{e} ədədinin kvadratı {kv}-dir və {tip} ədəddir.")

# proqram()

# import time

# # Dekorator funksiyanın təyini
# def vaxt_olcen_dekorator(func):
#     def wrapper():
#         baslama_vaxti = time.time()  # Funksiyanın başlama vaxtı
#         func()                       # Əsas funksiyanı çağır
#         bitme_vaxti = time.time()    # Funksiyanın bitmə vaxtı
#         print(f"Funksiya {bitme_vaxti - baslama_vaxti:.2f} saniyə çəkdi")
#     return wrapper

# # Dekoratorun tətbiqi (@ sintaksisi)
# @vaxt_olcen_dekorator
# def selam_ver():
#     time.sleep(1)  # 1 saniyə gözlə
#     print("Salam, Dünya!")

# # Funksiyanı çağır
# selam_ver()
# def menim_dekoratorum(func):
#     def ortuk_funksiya():
#         print("Funksiya baslamazdan evvelki emeliyyat")
#         func()
#         print("funksiya bitdikden sonraki emeliyyat")
#     return ortuk_funksiya
# @menim_dekoratorum
# def salam_ver():
#     print("Salam dunya!")
# salam_ver()
# def get_ice_cream():
#     print("Budur sizin dondurmaniz")
# get_ice_cream()

# def add_sprinkles(func):
#     def wrapper():
#         print("ustune skolad elave etdiniz")
#         func()
#     return wrapper
# @add_sprinkles
# def get_ice_cream():
#     print("budur sizin dondurmaniz")
# get_ice_cream()

# def add_fudge(func):
#     def wrapper():
#         print("Ustune skolad elave etdiniz")
#         func()
#     return wrapper
# @add_sprinkles
# @add_fudge
# def get_ice_cream():
#     print("budur sizin dondurmaniz")
# get_ice_cream()
# def add_sprinkles(func):
#     def wrapper(*args, **kwargs):   # istənilən sayda arqument qəbul edir
#         print("✨ Üstünə sprinkles əlavə etdiniz!")
#         func(*args, **kwargs)       # həmin arqumentləri əsas funksiyaya ötürür
#     return wrapper

# def add_fudge(func):
#     def wrapper(*args, **kwargs):
#         print("🍫 Üstünə şokolad sousu əlavə etdiniz!")
#         func(*args, **kwargs)
#     return wrapper

# @add_sprinkles
# @add_fudge
# def get_ice_cream(flavor):
#     print(f"🍦 Budur sizin {flavor} dadlı dondurmanız!")

# get_ice_cream("vanil")
# get_ice_cream("şokolad")
# def menim_dekeratorum(func):
#     def ortuk_funksiya():
#         print("Evvelce hazirliq isleri gorulur")
#         func()
#         print("sonra isler yekunlasir")
#     return ortuk_funksiya
# @menim_dekeratorum
# def salam_ver():
#     print("Salam dunya!")
# salam_ver()

# def my_decorator(func):
#     def wrapper():
#         print("Baslangic")
#         func()
#         print("Son")
#     return wrapper
# @my_decorator
# def py_oyrenme():
#     print("Men Python oyrenirem")
# py_oyrenme()

# def cagiris_gostericisi(func):
#     def wrapper():
#         print("Funksiya indi cagirilir...")
#         func()
#         print("Funksiya icrasi bitdi!")
#     return wrapper
# @cagiris_gostericisi
# def salam_de():
#     print("Salam Kenan!")
# salam_de()

# def baslangic_dayan(func):
#     def wrapper():
#         print("Baslamaga hazirlasiriq...")
#         func()
#         print("Program dayandirildi.")
#     return wrapper
# @baslangic_dayan
# def islek_program():
#     print("Program isleyir")
# islek_program()

# def ishlem(func):
#     def wrapper():
#         print("Ishlem bashlayir...")
#         func()
#         print("Ishlem bitdi.")
#     return wrapper
# @ishlem
# def hesablama():
#     print("Hesablama aparilir...")
# hesablama()

# def funksiya_adi_goster(func):
#     def wrapper():
#         print(f"'{func.__name__}'funksiyasi cagirilir...")
#         func()
#         print(f"'{func.__name__}' funksiyasinin icrasi bitdi.")
#     return wrapper
# @funksiya_adi_goster
# def salam():
#     print("Salam Kenan")
# salam()

# def my_decorator(func):
#     def wrapper():
#         print(f"'{func.__name__}' bashlayir...")
#         func()
#         print(f"'{func.__name__}' bitdi")
#     return wrapper
# @my_decorator
# def prosses():
#     print("Ish gedir...")
# prosses()

# def my_decorator_arg(func):
#     def wrapper(ad):
#         print(f"Funksiya '{func.__name__}' indi cagirilir...")
#         func(ad)
#         print(f"Funksiya '{func.__name__}' icra bitdi")
#     return wrapper
# @my_decorator_arg
# def salam_ad(ad):
#     print(f"Salam {ad}!")
# salam_ad(ad=input("Adinizi qeyd edin:"))

# def ikiqat_decorator(func):
#     def wrapper(reqem):
#         print(f"Funksiya '{func.__name__}' isine hazirlasir...")
#         func(reqem*2)
#         print(f"'{func.__name__}' funksiyasi basha catdi.")
#     return wrapper
# @ikiqat_decorator
# def hesablama(reqem):
#     print(f"Netice:{reqem}")
# hesablama(int(input("Her hansi bir eded daxil edin:(Yalnizca tam eded daxil ede bilersiz):")))

# def uzunluq_decorator(func):
#     def wrapper(metin):
#         print(f"{func.__name__} cagirildi")
#         func(metin)
#         herf_sayi=sum(1 for simvol in metin if simvol.isalpha())
#         print(f"Metndeki herflerin sayi: {herf_sayi}")
#     return wrapper
# @uzunluq_decorator
# def ekrana_yaz(metin):
#     print(metin)
# ekrana_yaz("Salam Kenan! 123:")

# def reqem_sayi_decerator(func):
#     def wrapper(metin):
#         print(f"'{func.__name__}' funksiyasi cagirilir...")
#         func(metin)
#         reqem_sayi=sum(1 for simvol in metin if simvol.isdigit())
#         print(f"Metindeki reqemlerin sayi: {reqem_sayi}")
#     return wrapper
# @reqem_sayi_decerator
# def ekrana_yaz(metin):
#     print(metin)
# ekrana_yaz("Python 2025-de Kenan terefinden oyrenilir.Ve texmini 6 ay muddetinde davam edecek")

# def info_decorator(func):
#     def wrapper(ad,yas):
#         print("Melumat yigilir....")
#         func(ad,yas)
#         print("Melumat ugurla gosterildi.")
#     return wrapper
# @info_decorator
# def istifadecini_salamla(ad,yas):
#     print(f"Salam {ad},Sen bu il artiq {yas} yasindasan")
# istifadecini_salamla(ad=input("Zehmet olmasa adinizi qeyd edin:"),yas=int(input("Zehmet olmasa yasinizi qeyd edin:")))

# def riyazi_hesablama(func):
#     def wrapper(a,b):
#         # netice=a+b
#         print("Hesablama baslayir...")
#         func(a,b)
#         print("Hesablama bitdi.")
#     return wrapper
# @riyazi_hesablama
# def emeliyyat(a,b):
#     print(f"Netice: {a+b}")
# emeliyyat(5,7)

# def riyazi_cixma(func):
#     def wrapper(a,b):
#         print("Cixma emeliyyati baslayir...")
#         func(a,b)
#         print("cixma emeliyyati bitdi.")
#     return wrapper
# @riyazi_cixma
# def minus_operation(a,b):
#     print(f"a={a},b={b}; a-b ;Netice:{a-b}")
# minus_operation(10,3)

# def args_decorator(func):
#     def wrapper(*args):
#         print(f"Funksiya isleyir...")
#         netice = func(*args)
#         print(f"Funksiyanin neticesi: {netice}")
#         print("Funksiya bitdi.")
#         return netice
#     return wrapper

# @args_decorator
# def toplama(*args):
#     return sum(args)  # burda sadece args veririk

# # İstifadə
# ededler = input("Istediyiniz qeder tam eded daxiledin (vergül ilə ayırın): ")
# ededler_list = [int(x) for x in ededler.split(",")]
# toplama(*ededler_list)

# def args_decorator(func):
#     def wrapper(*args):
#         print("Funksiya isleyir")
#         netice=func(*args)
#         print(f"Funksiyanin neticesi: {netice}")
#         print("Funksiya bitdi")
#         return netice
#     return wrapper
# @args_decorator
# def toplama(*args):
#     return sum(args)
# ededler=input("Istediyiniz qeder ededler daxil edin(bosluq ile ayirin):")
# ededler_list=[int(x) for x in ededler.split(" ")]
# toplama(*ededler_list)

# def my_decorator(func):
#     def wrapper(**kwargs):
#         print("Funksiya cagirildi")
#         print("Kwargs:",kwargs)
#         result=func(**kwargs)
#         print("Funksiya bitdi")
#         return result
#     return wrapper
# @my_decorator
# def  salamla(ad=None,yas=None):
#     print(f"Salam {ad},{yas} yasindasan")
# salamla(ad="Kenan",yas=25)

# def validate(func):
#     def wrapper(**kwargs):
#         if "age" not in kwargs or kwargs["age"]<18:
#             print("Yas telebi odenmir ❌")
#             return None
#         return func(**kwargs)
#     return wrapper
# @validate
# def register_user(name=None,age=None):
#     print(f"✅ {name} uğurla qeydiyyatdan keçdi!")
# register_user(name=input("Adinizi qeyd edin:"),age=int(input("Yasinizi qeyd edin:")))

# def check_data(func):
#     def wrapper(**kwargs):
#         email=kwargs.get("email")
#         password=kwargs.get("password")
#         if not email or "@" not in email:
#             print("Email duzgun deyil")
#             return None
#         if not password or len(password)<6:
#             print("Sifre duzgun deyil")
#             return None
#         return func(**kwargs)
#     return wrapper
# @check_data
# def login(email=None,password=None):
#     print(f"✅ {email} ilə uğurla giriş etdiniz!")
# # login(email="kenanmail.com", password="123456")
# # login(email="kenan@gmail.com", password="123")

# def check_data(func):
#     def wrapper(**kwargs):
#         email=kwargs.get("email")
#         password=kwargs.get("password")
#         if not email or "@" not in email:
#             print("Email-niz dogru deyil.'@' isaresi yazmagi unutmayin")
#             return None
#         if not password or len(password)<6:
#             print("Sifreniz dogru deyil.sifre 6 xanadan ibaret olmalidir")
#             return None
#         return func(**kwargs)
#     return wrapper
# @check_data
# def login(email=None,password=None):
#     print(f"Siz {email} ile ugurla qeydiyyatdan kecdiniz.")
# login(email="kenan.com",password="123456")

# def validate_user(func):
#     def wrapper(**kwargs):
#         username=kwargs.get("username")
#         age=kwargs.get("age")

#         if not username or len(username)<3:
#             print("Istifadeci adiniz cox qisadir.En azi 3 smvol olmalidir")
#             return None
#         if not age or not isinstance(age,int) or age<18:
#             print("Yaşınız uyğunsuzdur. 18 yaşından kiçik olmamalıdır.")
#             return None
#         return func(kwargs)
#     return wrapper
# @validate_user
# def register_user(username=None,age=None):
#     print(f"{username} adlı istifadəçi uğurla qeydiyyatdan keçdi!")
# register_user(username="Kenan", age=25)
# register_user(username="Ki", age=20)
# register_user(username="Ali", age=16)

#  abs()
# print(abs(-3.5))
# print(abs(14))
# print(abs(0))
# a=3+4j
# print(abs(a))
# print(abs("salam"))
# print(abs(-123))
# print(abs(56))
# print(abs(0))

# q=5+12j
# print(abs(q))

# a=15
# b=3

# print(abs(a-b))

#    enumerate()
# meyveler=["alma","armud","banan"]
# for index,meyve in enumerate(meyveler):
#     print(index,meyve,end=" ")

# meyveler=["alma","armud","banan"]
# for index,meyve in enumerate(meyveler,start=1):
#     print(index,meyve)

# menu=["pizza","burger","salat"]
# print("Menyu:")
# for i,item in enumerate(menu,start=1):
#     print(f"{i}.{item}")
# soz="Python"
# for i,herf in enumerate(soz):
#     print(f"{i}->{herf}")

# numbers=[10,20,30,40,50]
# for i,num in enumerate(numbers):
#     if num==30:
#         print(f"Tapildi! Indeks:{i},reqem-{num}")
# print(list(enumerate(["a","b","c","d","e"])))
# oyunlar=["FIFA","PUBG","GTA","Valorant","CS:GO"]
# for i,item in enumerate(oyunlar,start=1):
#     print(i,item)

# heyvanlar=["pisik","it","aslan","at","qus"]
# for i,heyvan in enumerate(heyvanlar,start=1):
#     if heyvan=="aslan":
#         print(f"Aslan tapildi!Indeks:{i}")

# sozler=["python","java","c","golang","javascript"]
# for i,soz in enumerate(sozler,start=0):
#     print(i,soz)
#     if len(soz)>5:
#         print(f"Bu soz uzun sozdur -> {soz}")
# # print(i,soz)
# filmler=["Interstellar","Up","Avatar","Jaws","The Martian","It"]
# for i,film in enumerate(filmler,start=1):
#     print(i,film)
#     if len(film)<5:
#         print(f"Qisa film adi tapildi ->{film} (indeks: {i})")

# menu=["Pizza","Burger","Salat","Doner","Hot-Dog"]
# print("Menyu:")
# for i,yemekler in enumerate(menu,start=1):
#     print(i,yemekler)
# while True:
#     secim=int(input("Seçim et (1-5):"))
#     if 1<=secim<=len(menu):
#         print(f"Sen {menu[secim-1]} secdin!")
#         break
#     else:
#         print("Secim duzgun deyil!")
# istifadeciler = []
# while True:
#     print("\n1. İstifadəçi əlavə et")
#     print("2. Siyahini göstər")
#     print("3. cixis")

#     secim = int(input("Secim et:"))
    
#     if secim == 1:
#         ad = input(f"Ad daxil edin:")
#         istifadeciler.append(ad)
#         print(f"{ad} siyahiya elave olundu")
#     elif secim == 2:
#         print("Istifadecilerin siyahisi:")
#         for i, ad in enumerate(istifadeciler, start=1):
#             print(i, ad)
#     elif secim == 3:
#         print("Program dayandirildi!")
#         break

# istifadeciler=[]
# while True:
#     print("\n1.Istifadeci elave et:")
#     print("2.Siyahini gsoter.")
#     print("3.Cixis")
    
#     secim=int(input("Secim et (1-3):"))
    
#     if secim==1:
#         ad=input("Ad daxil edin:")
#         istifadeciler.append(ad)
#         print(f"{ad} siyahiya elave olundu")
#     elif secim==2:
#         for i,ad in enumerate(istifadeciler,start=1):
#             print(i,ad)
#     elif secim==3:
#         print("Program dayandirildi!")
#         break
# print(any("Hello world!"))
# print(any([0,0,1]))
# print(any([0,0,0,]))
# print(any([False,True]))
# print(any([False,False]))
# nums=[0,4,0,0]
# if any(nums):
#     print("Siyahida sifir olmayan element var!")
# else:
#     print("Butun elementler sifirdir")

# login=input("Logininizi qyed edin:")
# has_digit=any(char.isdigit() for char in login)
# if has_digit:
#     print("Login dogrudur")
# else:
#     print(f"Loginde reqem istifade olunmayib,Yeniden cehd edin")
# nums=[0,0,0,1,0]
# print(any(nums))

# parol=input("Parol qeyd edin:(En azi 1 boyuk herf olmalidir)-")
# yoxlama=any(char.isupper() for char in parol)

# if yoxlama:
#     print("Boyuk herf var")
# else:
#     print("Boyuk herf yoxdur")
# az_eng={
#     "ı":"i",
#     "I":"I",
#     "ə":"e",
#     "Ə":"E",
#     "ü":"u",
#     "Ü":"U",
#     "ö":"o",
#     "Ö":"O",
#     "ğ":"g",
#     "Ğ":"G",
#     "ç":"c",
#     "Ç":"C",
#     "ş":"s",
#     "Ş":"S"
# }

# def english_translate(func):
#     def wrapper(*args,**kwargs):
#         result=func(*args,**kwargs)
#         for aze,eng in az_eng.items():
#             result=result.replace(aze,eng)
#         return result
#     return wrapper
# @english_translate
# def eng_lang(ad,soyad):
#     return "Salam hormetli {} {}, necesiniz?".format(ad,soyad)
# print(eng_lang("Kənan","Bağırov"))

