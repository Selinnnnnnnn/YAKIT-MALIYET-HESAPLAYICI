mesafe = float(input("Gidilecek mesafe (km): "))
tuketim = float(input("100 km yakıt tüketimi (litre): "))
litre_fiyat = float(input("Litre fiyatı (TL): "))

if mesafe > 0 and tuketim > 0 and litre_fiyat > 0:
    yakit = mesafe * tuketim / 100
    toplam = yakit * litre_fiyat
    print(f"Harcanacak yakıt: {yakit:.2f} litre")
    print(f"Toplam maliyet: {toplam:.2f} TL")
else:
    print("Lütfen geçerli değerler giriniz!")
