login = input("Login kiriting: ")

if login.isalnum() and len(login) >= 5:
    print("Login qabul qilindi")
else:
    print("Login noto'g'ri")