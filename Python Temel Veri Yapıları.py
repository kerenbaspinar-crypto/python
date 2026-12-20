sayilar = [10, 20, 30, 40, 50, 60]
sayilar.insert(0,5)
sayilar.append(70)
sayilar.remove(30)
print(sayilar)
sebzeler = ["patlıcan", "kabak", "bezelye"]
ters_sebzeler = sebzeler[::-1]
print(ters_sebzeler)
print(sebzeler)
meyveler = ["elma", "muz", "cilek", "kivi"]
meyveler.reverse()
meyveler.append("mango")
meyveler.remove("kivi")
print(meyveler)
tamkare_sayilar = [i**2 for i in range(1,21) if i % 3 == 0]
print(tamkare_sayilar)