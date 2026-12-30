# Sayının pozitif, negatif veya sıfır olma durumu
sayi = int(input("Bir sayı girin: "))

if sayi > 0:
    print("Sayı pozitiftir.")
elif sayi < 0:
    print("Sayı negatiftir.")
else:
    print("Sayı sıfırdır.")
# Alışveriş tutarına göre kargo ve indirim hesaplama
sepet_tutari = float(input("Sepet tutarını girin(TL):"))

if sepet_tutari >= 500:
    indirimli_tutar = sepet_tutari * 0.8
    print(f"%20 indirim kazandınız! Ödenecek tutar: {indirimli_tutar} TL (Kargo bedava!)")
elif sepet_tutari >=250:
    print("Kargo bedava!")
else:
    print("35 tl sipariş ücreti var.")
# Çoklu koşul bağlaçları (and/or)
kullanici_adi = "Aziz Kerem"
sifre = "315648"
hesap_aktif = True
if kullanici_adi == "Aziz Kerem" and sifre == "315648" and hesap_aktif:
    print("Giriş başarılı. Hoş geldiniz.")
elif kullanici_adi != "Aziz kerem" or sifre != "315648" and hesap_aktif:
    print("Kullanıcı adı veya şifre hatalı.")
else:
    print("Hesabınız askıya alınmış.")
# İç içe koşullar
yas = 22
ehliyet_var_mi = True

if yas >= 22:
    if ehliyet_var_mi:
        print("Araç kiralayabilirsiniz.")
    else:
        print("Yaşınız tutuyor ancak ehliyetiniz yok.")
else:
    print("Araç kiralamak için 18 yaşından büyük olmalısınız.")