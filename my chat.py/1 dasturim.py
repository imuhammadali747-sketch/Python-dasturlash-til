# Foydalanuvchidan ism so'rab, unga salom beradigan dastur



# Foydalanuvchidan ism so'rab, unga salom beradigan dastur

ism = input("Ismingizni kiriting: ")
print("Salom,", ism + "!")

while True:
    savol = input("Sizga qanday yordam bera olaman? (chiqish uchun 'exit' deb yozing): ")
    if savol.lower() == "exit":
        print("Xayr,", ism + "!")
        break
    elif "sinf" in savol.lower():
        print("Men sun'iy intellektman, sinfda o'qimayman. Sizchi, qaysi sinfdasiz?")
    elif "ism" in savol.lower():
        print(f"Sizning ismingiz: {ism}")
    else:
        print("Kechirasiz, bu savolga javob bera olmayman. Boshqa savol bormi?")
print("Dastur tugadi.")