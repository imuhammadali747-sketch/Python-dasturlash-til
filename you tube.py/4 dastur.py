day=int(input("Kunni kiriting: "))
month=int(input("Oyni kiriting: "))


day_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


if month < 1 or month > 12:
    print("Bunday oy yoq!")
elif day < 1 or day > day_in_months[month - 1]:
    print("Bunday sana yoq!")
else:
    if day == day_in_months[month - 1]:
        month += 1
        day = 1
    else:
        day += 1

    if month > 12:
        month = 1

    print(f" {day:02}.{month:02}")

