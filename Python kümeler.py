Kume = set()
sayilar = {1, 2, 3, 2, 1}
listeden = set(["a", "b", "c"])
print(len(sayilar))
print(2 in sayilar)
# Ekleme ve silme alıştırması
k = {1, 2}
k.add(3)
k.remove(2)
k.discard(33)
k.update([4, 5, 6])
print(k)
# Listedeki tekrarlanan verileri temizleme alıştırması
ziyaretciler_listesi = ["Ahmet", "Hasan", "Ahmet", "Hasan", "Aziz", "Nevra",]
temiz_liste = list(set(ziyaretciler_listesi))
print(temiz_liste)
# İki hiper araba için ortak ve farklı özellikleri bulma
Bugatti_Chiron = {"hiper araba", "1600hp", "Fransa'da yapıldı."}
Koenigsegg_Jesko = {"hiper araba", "1600hp", "İsveç'te yapıldı."}
her_ikisi = Bugatti_Chiron & Koenigsegg_Jesko
print(her_ikisi)
sadece_Bugatti_Chiron = Bugatti_Chiron - Koenigsegg_Jesko
print(sadece_Bugatti_Chiron)
sadece_Koenigsegg_Jesko = Koenigsegg_Jesko - Bugatti_Chiron
print(sadece_Koenigsegg_Jesko)
# Metin içince benzersiz kelimeleri bulma