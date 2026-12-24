parol = input("Parol kiriting: ")

if len(parol) >= 6 and not parol.isdigit():
    print("Parol qabul qilindi")
else:
    print("Parol talabga javob bermaydi")