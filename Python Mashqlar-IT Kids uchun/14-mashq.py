# foydalanuvchi ikki son so'rang ularning katta kichikligi aniqlang

son1 = float(input("Birinchi sonni kiriting: "))
son2 = float(input("Ikkinchi sonni kiriting: "))
if son1 > son2:
    print(f"{son1} katta {son2} dan")
elif son1 < son2:
    print(f"{son1} kichik {son2} dan")
else:
    print("Ikkala son teng")
