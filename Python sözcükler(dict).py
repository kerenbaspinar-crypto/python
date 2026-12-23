# Python sözcükler(dict)
# Temel işlemler (oluşturma ve ekleme)
# 1. alıştırma
veri = ["On", "Yirmi", "Otuz", "Kırk", "Elli"]
degerler = [10, 20, 30, 40, 50]
sonuc = dict(zip(veri, degerler))
print(sonuc)
# 2. alıştırma
grup1 = {"Aziz": 1, "Ahmet": 2, "Hasan": 3}
grup2 = {"Nevra": 4, "Melisa": 5}

birleştirme = grup1 | grup2
print(birleştirme)
# döngü ve koşul kullanarak sözlük
# 3. alıştırma
metin = "Aziz Kerem Başpınar"
sayac = {}
for harf in metin:
    if harf != " ":
        sayac[harf] = sayac.get(harf, 0) + 1

print(sayac)
# 4. alıştırma
daglar = {"Everest Dağı": 8848, "Agrı Dağı": 5137, "Erciyes Dağı": 3917, "Uludağ": 2543}
en_yuksek = max(daglar, key=daglar.get)
en_alcak = min(daglar, key=daglar.get)
print(f"en alcak: {en_alcak}, en yuksek: {en_yuksek}")
# iç içe sözlükler ve sözlük kavrama
# 5. alıştırma
sirket = {
    "calısan1": {"isim": "Mehmet", "maas": 48000},
    "calısan2": {"isim": "Arda", "maas": 75000}
    }
for bilgi in sirket.values():
    print(f"{bilgi["isim"]}: {bilgi["maas"]} TL")
# 6. alıştırma
kareler = {x: x**2 for x in range (1,6)}
print(kareler)