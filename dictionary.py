# masin={
#     "marka":"BMW",
#     "Model":"E60 M5",
#     "Buraxilis_ili":2005,
#     "Reng":["qara","asfalt","goy","ag"],
#     "motor_gucu":350
# }
# print(masin)
# print(masin["Model"])
# print(masin.get("Reng"))
# masin["Buraxilis_ili"]=2006
# print(masin)
# masin["motor_gucu"]=400
# print(masin)
# masin["istehsal_olkesi"]="Almanya"
# print(masin)
# masin.pop("istehsal_olkesi")
# print(masin)
# for deyer in masin:
#     print(deyer,"->",masin[deyer])






# //////////////////////////////////////////////////////////////////////////////////////////////////////////////
# users=[
#     {"name":"akif","username":"a456","password":"1234","blocked":False},
#     {"name":"senan","username":"sm_ov","password":"5423s","blocked":False},
#     {"name":"kamal","username":"km123","password":"34-kk-325","blocked":True},
# ]


# ****************************************************************************************
#  username=input("Username-zi daxil edin:")
# for user in users:
#     if username==user["username"]:
#         print("Salam",user["username"],"sehifeye xos geldiniz.")
#         break
# else:
#         print("Username yalnisdir,zehmet olmasa yeniden cehd edin")


# ****************************************************************************************
# password=input("Sifrenizi daxil edin:")
# for user in users:
#     if password==user["password"]:
#         print("Sifre dogrudur,Sehifeye xos geldiniz")
#         break
# else:
#     print("Sifreniz yalnisdir,yeniden cehd edin")


# ***************************************************************************************
# username = input("Username-zi daxil edin: ")
# for user in users:
#     if user["username"] == username:
#         if user["blocked"]==True:
#             print(user["username"], "hesabiniz blok olunub, daxil ola bilmezsiniz.")
#         else:
#             print("Her sey qaydasindadir,", user["username"], "- sehifeye xos geldiniz!")
#         break
# else:
#     print("Bu adda istifadəçi tapilmadi.")


# *****************************************************************************************


# user={
#     'name':'Elnur',
#     'height':179,
#     'phone': {
#         'moddel':'Iphone'
#     },
#     'orders':['book','mouse','mousepad']
#     }

# user['height']=195
# print(user)


# user['phone']['moddel']='Samsung'
# print(user)


# # user.pop('name')
# # print(user)

# del user['name']
# print(user)


# if 'book' in user['orders']:
#     user['orders'].remove('book')
# user['orders'].append('ball')
# user['orders'].append('headphones')
# print(user)


# shop = {
#     "t-shirt": 59.00,
#     "jeans": 75.00,
#     "sweatshirt": 60.00,
#     "shoes": 124.99,
#     "jacket": 154.90
# }

# mehsul=input("Mehsul adini daxil edin:")
# qiymet=shop.get(mehsul)
# print(qiymet)

# shop["pants"],shop["shorts"]=79.00,49.00
# print(shop)

# say=len(shop)
# print(say)
# adlar=["mariya","gendalf"]
# peseler=["programci","sehrbaz"]
# # netice={}
# # for ad,pese in zip(adlar,peseler):
# #     netice[ad]=pese
# # print(netice)
# netice={ad: pese for ad,pese in zip(adlar,peseler)}
# print(netice)
# super_qehremanlar={"bat":"zengin","spider":"fotoqraf","super":"krypton"}

# duzeldilmis_version={acar+"man": deyer for acar,deyer in super_qehremanlar.items()}
# print(duzeldilmis_version)
# meyveler={"alma":1,"banan":2,"nar":3}

# yeni_qiymet={meyve: qiymet*2 for meyve,qiymet in meyveler.items()}
# print(yeni_qiymet) 

products = {
    "sud": 1.70,
    "soda": 1.50,
    "su": 1.70,
    "kofe": 1.80,
    "kola": 1.50
}
faiz = 0.25

yeni_qiymet={item:value*faiz for(item,value) in products.items()}
print(yeni_qiymet)
