fayl = input("Fayl nomini kiriting: ")

if fayl.endswith(".jpg"):
    print("Rasm fayli")
elif fayl.endswith(".mp3"):
    print("Audio fayl")
else:
    print("Noma'lum fayl")