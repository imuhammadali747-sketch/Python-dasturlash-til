ADMIN_LOGIN = "admin"
ADMIN_PASSWORD = "1234"

# Bir nechta do'konlar uchun lug'at
shops = {
    "1": {"name": "yangi hayot", "products": {}},
    "2": {"name": "sabxoz", "products": {}},
    "3": {"name": "gaiston", "products": {}}
}

def select_shop():
    print("Do'konni tanlang:")
    for key, shop in shops.items():
        print(f"{key}. {shop['name']}")
    tanlov = input("Tanlang (raqam): ")
    if tanlov in shops:
        print(f"{shops[tanlov]['name']} tanlandi.")
        return shops[tanlov]['products']
    else:
        print("Noto'g'ri tanlov! Default do'kon tanlandi.")
        return shops["1"]["products"]

def admin_login():
    print("\n--- ADMIN KIRISH ---")
    login = input("Login: ")
    password = input("Parol: ")
    if login == ADMIN_LOGIN and password == ADMIN_PASSWORD:
        print("Xush kelibsiz, admin!")
        return True
    else:
        print("Login yoki parol noto'g'ri!")
        return False

def admin_panel(products):
    while True:
        print("\n--- ADMIN PANEL ---")
        print("1. Mahsulot qo'shish")
        print("2. Mahsulot o'chirish")
        print("3. Narxini o'zgartirish")
        print("4. Orqaga")
        choice = input("Tanlang (1/2/3/4): ")
        if choice == '1':
            name = input("Mahsulot nomi: ")
            price = float(input("Narxi: "))
            products[name] = price
            print(f"{name} qo'shildi.")
        elif choice == '2':
            name = input("O'chiriladigan mahsulot nomi: ")
            if name in products:
                del products[name]
                print(f"{name} o'chirildi.")
            else:
                print("Mahsulot topilmadi.")
        elif choice == '3':
            name = input("Narxi o'zgartiriladigan mahsulot nomi: ")
            if name in products:
                price = float(input("Yangi narxi: "))
                products[name] = price
                print(f"{name} narxi yangilandi.")
            else:
                print("Mahsulot topilmadi.")
        elif choice == '4':
            break
        else:
            print("Noto'g'ri tanlov!")

def mahsulot_qidiruv(qidiruv, products):
    natija = []
    for name in products:
        if qidiruv.lower() in name.lower():
            natija.append(name)
    return natija

def sotuv_panel(products):
    savat = []
    while True:
        print("\n--- SOTUV PANEL ---")
        print("1. Mahsulot qo'shish savatga")
        print("2. Jami hisobni ko'rsatish")
        print("3. Orqaga")
        choice = input("Tanlang (1/2/3): ")
        if choice == '1':
            qidiruv = input("Mahsulot nomini kiriting (qidiruv): ")
            natijalar = mahsulot_qidiruv(qidiruv, products)
            if not natijalar:
                print("O'xshash mahsulot topilmadi.")
            else:
                print("O'xshash mahsulotlar:")
                for i, name in enumerate(natijalar, 1):
                    print(f"{i}. {name} - {products[name]} so'm")
                tanla = input("Qaysi mahsulotni savatga qo'shmoqchisiz? (raqam): ")
                if tanla.isdigit() and 1 <= int(tanla) <= len(natijalar):
                    tanlangan = natijalar[int(tanla)-1]
                    savat.append(products[tanlangan])
                    print(f"{tanlangan} savatga qo'shildi.")
                else:
                    print("Noto'g'ri tanlov!")
        elif choice == '2':
            print(f"Jami: {sum(savat)} so'm")
        elif choice == '3':
            break
        else:
            print("Noto'g'ri tanlov!")

# Dastur boshida do'kon tanlash
products = select_shop()

while True:
    print("\n1. Admin panel")
    print("2. Sotuv panel")
    print("3. Chiqish")
    tanlov = input("Tanlang (1/2/3): ")
    if tanlov == '1':
        if admin_login():
            admin_panel(products)
    elif tanlov == '2':
        sotuv_panel(products)
    elif tanlov == '3':
        print("Dastur tugadi.")
        break
    else:
        print("Noto'g'ri tanlov!")