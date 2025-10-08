def kalkulator_simple():
    while True:
        print("\nPilih Operasi:")
        print("1. Tambah (+)")
        print("2. Kurang (-)")
        print("3. Kali   (*)")
        print("4. Bagi   (/)")
        print("5. Keluar")

        pilihan = input("Pilihan (1/2/3/4/5): ")

        if pilihan == '5':
            print("Selesai.")
            break

        elif pilihan in ('1', '2', '3', '4'):
            try:
                a = float(input("Angka pertama: "))
                b = float(input("Angka kedua: "))
            except ValueError:
                print("Input tidak valid.")
                continue

            if pilihan == '1':
                hasil = a + b
                op = '+'
            elif pilihan == '2':
                hasil = a - b
                op = '-'
            elif pilihan == '3':
                hasil = a * b
                op = '*'
            elif pilihan == '4':
                if b != 0:
                    hasil = a / b
                    op = '/'
                else:
                    print("Error: Pembagian nol.")
                    continue

            print(f"Hasil: {a} {op} {b} = {hasil}")

        else:
            print("Pilihan tidak dikenal.")

kalkulator_simple()
