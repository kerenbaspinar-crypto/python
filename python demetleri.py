# 1. tuple erişim ve dilimlenme
renkler = ("kırmızı", "yeşil", "mavi", "Sarı", "mor")
print("İlk renk:", renkler[0])
print("Son renk:", renkler[-1])
print("Ortadaki renkler:", renkler[1:4])
# 2. tuple açma
urun  = ("klavye", 1450, True)
ad, fiyat, stokta_mi = urun
print(ad, fiyat, stokta_mi)
#
noktalar = [(1, 2), (3,8)]
for x, y in noktalar:
    print(x + y)
# dilimleme ve + operatörü
sayilar = (10, 20, 30, 40)
sayilar = sayilar[:2] + (35,) + sayilar[3:]
print(sayilar)

sehirler  = ("İstanbul", "Ankara", "Bursa")
sehirler = sehirler[:1] + ("İzmir",) + sehirler[2:]
print(sehirler)
# tuple metotları (count ve  ındex)
notlar = (85, 90, 70, 85, 100, 85)
print(notlar.count(85))
print(notlar.count(100))

notlar = (100, 80, 95, 85, 80, 75)
print(notlar.index(100))
print(notlar.index(85, 1))
if 60 in notlar:
    print(notlar.index(60))
else:
    print("Not bulunamadı.")
harfler = ("a", "b", "c", "d", "a")
print(harfler.count("a"))
print(harfler.count("b"))