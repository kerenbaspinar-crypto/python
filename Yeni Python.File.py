dogum_yili =int(input("Dogum yılınız nedir?"))
yas = 2026 - dogum_yili
print("Yaşınız:", yas)

boy = float(input("Boyunuzu metre cinsinden girin "))
kilo = float(input("kilonuzu kilogram cinsinden girin "))
print("boy", boy)
print("kilo", kilo)
vki = kilo / (boy * boy)
if vki < 18.5:
    print("Durum: Zayıf")
elif 18.5 < vki < 25:
    print ("Durum: Normal")
elif 25 < vki <30:
    print ("Durum Fazla kilolu")
elif 30 < vki < 40:
    print ("Durum: Obez")
else:
    print("Durum: Aşırı obez")

print ("vki:", round (vki, 2))