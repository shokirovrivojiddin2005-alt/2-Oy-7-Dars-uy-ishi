ism = input("Ismingizni kiriting: ")

if not ism[:1].isupper():
    ism = ism.capitalize()

print(f"Salom, {ism}!")