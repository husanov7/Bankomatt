password = 1119
Balance = 12000

input_pass = int(input("Parolni kiriting: "))

menu = ["Balansni tekshirish", "Naqd pul olish", "Komunal Tolovlar", "Kredit tolovlar", "Mobil aloqa uchun tolov", "Parolni o'zgartirish", "SMS xabar ulash", ]

if input_pass == password:
    print("✅ Xush kelibsiz!")
    print(f"1 - {menu[0]}")
    print(f"2 - {menu[1]}")
    print(f"3 - {menu[2]}")
    print(f"4 - {menu[3]}")
    print(f"5 - {menu[4]}")
    print(f"6 - {menu[5]}")
    print(f"7 - {menu[6]}")
    choose = int(input("Menudan birini tanlang: "))

    if choose == 1:
        print(f"Sizning hisobingizda: {Balance} so'm bor")
    elif choose == 2:
        summa = float(input("Yechmoqchi bo'lgan summani kiriting: "))
        if Balance >= summa:
            Balance -= summa
            print(f"Siz {summa} so'm yechib oldingiz.")
            print(f"Sizning yangi balansingiz: {Balance} so'm.")
                   
        else:
            print("❌ Hisobingizda mablag' yetarli emas.")
    elif choose == 3:
            print("💡 Komunal to‘lovlar:")
            print("1- Elektr energiyasi")
            print("2- Jarimalar")
            print("3- Gaz")
            print("4- Suv")
            print(" <- Orqaga")
    elif choose == 4:
         print("🏦 Kredit to‘lovlar:")
         print("1- Kredit raqami")
         print("Orqaga")
    elif choose == 5:
         print("📱 Mobil aloqa uchun to‘lov:")
         print("1- Uzmobile")
         print("2- Beeline")
         print("3- Usell")
         print("4- UMS")
         print("5- Perfectum")
         print("<-Orqaga")
    if choose == 6:
         new_pass = int(input("Yangi parol kiriting: "))
         password = new_pass
         print("✅ Parol muvaffaqiyatli o‘zgartirildi!")
         print("<- Orqaga")
    elif choose == 7:
         print("📩 SMS xabar sozlamalari:")
         print("1- SMS xabarni o'chirish")
         print("2- SMS xabarni yoqtirish")
         print("<- Orqaga")
         if choose > 7 or choose < 1:
              print("❌Bunday bo'lim mavjud emas.")
         
else:
    print("❌ Xato parol !!!")
   
