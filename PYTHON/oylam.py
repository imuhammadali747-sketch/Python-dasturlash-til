print("Mening oilam a'zolari:")

family = [
    {"ism": "Ismoil", "familya": "Usmanov", "kim": "dadam"},
    {"ism": "Muslima", "familya": "Dadabayeva", "kim": "oyim"},
    {"ism": "Ibrohim", "familya": "Usmanov", "kim": "bobom"},
    {"ism": "Husnida", "familya": "Usmanova", "kim": "buvim"},
    {"ism": "Hilola", "familya": "Ibrohimova", "kim": "opam kattasi"},
    {"ism": "Zilola", "familya": "Ibrohimova", "kim": "opam kichik"},
    {"ism": "Muhammad Ali", "familya": "Ibrohimov", "bu": "men"},
    {"ism": "Hadicha", "familya": "Ibrohimova", "kim": "singlim kattasi"},
    {"ism": "Aisha", "familya": "Ibrohimova", "kim": "singlim kichikgi"},
    
]

for i, a in enumerate(family, 1):
    print(f"{i}. Ism: {a['ism']}, Familya: {a['familya']}, Kim: {a['kim']}")

print("Mening oilam shulardan iborat!")