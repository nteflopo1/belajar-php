angka_rahasia = 123
tebakan = 0

while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan angka rahasia: "))

    if tebakan == angka_rahasia:
        print("Akses Diterima: Kode Benar!")
    else:
        print("Akses Ditolak: Coba lagi, Bosku!")

