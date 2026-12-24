raqam = input("Telefon raqamini kiriting: ")

if raqam.startswith("+998") and raqam[4:].isdigit():
    print("Telefon raqami to'g'ri")
else:
    print("Telefon raqami noto'g'ri")