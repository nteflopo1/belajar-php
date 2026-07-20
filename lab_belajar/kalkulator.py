def kalkulator():
    print("--- Kalkulator Sederhana ---")
    try:
        angka1 = float(input("Masukkan angka pertama: "))
        operasi = input("Pilih (+, -, *, /): ")
        angka2 = float(input("Masukkan angka kedua: "))

        if operasi == '+': print(f"Hasil: {angka1 + angka2}")
        elif operasi == '-': print(f"Hasil: {angka1 - angka2}")
        elif operasi == '*': print(f"Hasil: {angka1 * angka2}")
        elif operasi == '/':
            if angka2 != 0: print(f"Hasil: {angka1 / angka2}")
            else: print("Error: Tidak bisa membagi dengan nol!")
        else: print("Operasi tidak dikenal.")
    except ValueError:
        print("Error: Masukkan angka yang valid!")

kalkulator()
