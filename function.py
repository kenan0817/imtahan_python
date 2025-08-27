# def salamla(ad=input("Adinizi qeyd edin:")):
#     print(f"Salam Aleykum {ad},Bugun kefiniz necedir")
# salamla()

# def hal_ehval():
#     print("Necesen mans?")
# hal_ehval()
# def salam_ver(ad):
#     print(f"Salam {ad}!")
# salam_ver("Kenan")
# salam_ver("Serxan")

# def topla(a,b):
#     print(a+b)
# topla(5,4)
# print(type(topla))

# def melumatlar(ad=input("Adinizi qeyd edin:"),yas=int(input("Yasinizi daxil edin")),ixtisas=input("Ixstisasinizi daxil edin")):
#     print(f"Salam {ad} bey,Sizin yasiniz {yas}-dir ve siz {ixtisas} uzre mutexesissiz" )
# melumatlar()

# def salam_de():
#     print("Salam, Python!")
# salam_de()

# def salam_ver(ad):
#     print(f"Salam,<{ad}>")
# salam_ver("Kenan")
# salam_ver("Elxan")

# def topla(a,b):
#     print(a+b)
# topla(5,7)
# topla(10,20)

# def melumat_goster(ad,yas,seher):
#     print(f"Ad:<{ad}>,Yas:<{yas}>,Seher:<{seher}>")
# melumat_goster("Kenan",25,"Baki")

# def xosgeldin(ad=None):
#     if ad==None:
#         print(f"Salam, qonaq!")
#     else:
#         print(f"Salam, {ad}!")
# xosgeldin()
# xosgeldin("Kenan")

# def topla(a,b):
#     return(a+b)
# # print(topla(5,7))
# def cem(*numbers):
#     total=0
#     for number in numbers:
#         total+=number
#     print("Cem:",total)
# cem(1,2,3,4,5)

# def cem(*numbers):
#     total=0
#     for number in numbers:
#         total+=number
#     print(total)

# def melumatlar(**melumat):
#     for acar,deyer in melumat.items():
#         print(f"{acar}: {deyer}")
# melumatlar(ad=input("Adiniz:"),yas=int(input("Yasiniz:")),seher=input("Seheriniz:"))

# def topla(a,b):
#     return a+b
# result=topla(8,9)
# print(result)


# def topla(*reqemler):
#     eded=0
#     for reqem in reqemler:
#         eded+=reqem
#     print(f"Ededlerin cemi-{eded}")
# topla(1,2,3)
# topla(10,20)

# def maksimum(*args):
#     return max(args)
# print(maksimum(3, 7, 1, 9, 4))
# print(maksimum(10, 2))

# def maksimum(*args):
#     if not args:
#         return None
#     max=args[0]
#     for eded in args:
#         if eded>max:
#             max=eded
#     return max
# maksimum(1,2,3,4,5)
# print(maksimum(1,2,3,4,5))

# def maksimum(*args):
#     return sorted(args)[-1]
# print(maksimum(1,2,3,4,5))


# def en_boyuk_usaq():
#     # 1. Adları istə
#     adlar = input("Övladlarınızın adlarını vergüllə ayıraraq yazın: ").split(",")

#     # 2. Yaşları istə
#     yaslar_input = input("Övladlarınızın yaşlarını eyni ardıcıllıqla vergüllə ayıraraq yazın: ").split(",")

#     # 3. Yaşları int-ə çevir
#     yaslar = [int(yas) for yas in yaslar_input]

#     # 4. Ad və yaşı birləşdir (dictionary kimi)
#     usaqlar = dict(zip(adlar, yaslar))

#     # 5. Ən böyük yaşı tap
#     en_boyuk_ad = max(usaqlar, key=usaqlar.get)

#     # 6. Ekrana yaz
#     print(f"Sizin ən böyük övladınız: {en_boyuk_ad} ({usaqlar[en_boyuk_ad]} yaş)")

# # Funksiyanı çağır
# en_boyuk_usaq()

# def ededler(*cutler):
#     for
#  cut in cutler:
#         if cut%2==0:
#             print(cut)
#         else:
#             print("Cut eded yoxdur")
# print(ededler(1,2,3,4,5,6,7,8,9,10))


# tapsiriq 1
# def sozler(*herfler):
#     result=""
#     for herf in herfler:
#         result+=herf[0].upper()
#     return result
# print(sozler("amerika","birlesmis","statlari"))
# 1
# F=lambda m,a:m*a
# print(F(2,3))
# # 2
# a=lambda v,t:v/t
# print(a(12,6))
# # 4
# s=lambda a,t: a*(t**2)/2
# print(s(10,5))
# # 5
# E=lambda m,g,h:m*g*h
# print(E(9,8,5))
# # 6
# v=lambda s,t: s/t
# print(v(19,6))
# # 7
# W=lambda F,s: F*s
# print(W(100,2))

# result=lambda *args :sum([x for x in args])
# print(result(1,2,3,4,5))


# 2-ci usul 1 ci tapsiriq
# def test(*args):
#     return ("".join( [name[0].upper() for name in args]))
# print(test("avropa","tehlukesizlik","emekdasliq","teskilati"))
# print(test("amerika","birlesmis","statlari"))

