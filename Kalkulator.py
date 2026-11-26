print("=== KALKULATOR PYTHON LENGKAP ===")
print("Operator dua bilangan : + (tambah), - (kurang), * (kali), / (bagi), % (modulus), ^ (pangkat)")
print("Operator satu bilangan: persen (x% dari y atau x% menjadi desimal), sin, cos, tan (derajat)")
print("Ketik 'exit' atau 'keluar' untuk menghentikan program.")

while True:
    print("\n" + "-" * 40)
    opr = input("Pilih operator: ").strip().lower()

    if opr in ["exit", "keluar"]:
        print("Terima kasih, program selesai.")
        break

    if opr in ["sin", "cos", "tan"]:
        sudut = float(input("Masukkan sudut (dalam derajat): "))
        rad = math.radians(sudut)

        if opr == "sin":
            hasil = math.sin(rad)
            print(f"sin({sudut}°) = {hasil}")
        elif opr == "cos":
            hasil = math.cos(rad)
            print(f"cos({sudut}°) = {hasil}")
        elif opr == "tan":
            if abs(math.cos(rad)) < 1e-12:
                print(f"tan({sudut}°) = Tidak terdefinisi (tak hingga)")
            else:
                hasil = math.tan(rad)
                print(f"tan({sudut}°) = {hasil}")

    elif opr == "persen":
        mode = input("Ketik 'dari' (x% dari y) atau 'desimal' (x% ke desimal): ").strip().lower()
        if mode == "dari":
            persen_nilai = float(input("Masukkan persentase (%): "))
            bil = float(input("Masukkan bilangan: "))
            hasil = (persen_nilai / 100) * bil
            print(f"{persen_nilai}% dari {bil} = {hasil}")
        elif mode == "desimal":
            persen_nilai = float(input("Masukkan persentase (%): "))
            hasil = persen_nilai / 100
            print(f"{persen_nilai}% = {hasil}")
        else:
            print("Mode persen tidak tersedia.")

    elif opr in ["+", "tambah", "plus", "-", "kurang", "min", "*", "x", "kali", "/", "bagi", "%", "modulus", "sisa bagi", "^", "**", "pangkat"]:
        bil1 = float(input("Bil 1 = "))
        bil2 = float(input("Bil 2 = "))

        if opr in ["+", "tambah", "plus"]:
            hasil = bil1 + bil2
            print(f"{bil1} + {bil2} = {hasil}")
        elif opr in ["-", "kurang", "min"]:
            hasil = bil1 - bil2
            print(f"{bil1} - {bil2} = {hasil}")
        elif opr in ["*", "x", "kali"]:
            hasil = bil1 * bil2
            print(f"{bil1} x {bil2} = {hasil}")
        elif opr in ["/", "bagi"]:
            if bil2 == 0:
                print("Error: Pembagian dengan nol tidak diperbolehkan.")
            else:
                hasil = bil1 / bil2
                print(f"{bil1} / {bil2} = {hasil}")
        elif opr in ["%", "modulus", "sisa bagi"]:
            if bil2 == 0:
                print("Error: Modulus dengan nol tidak diperbolehkan.")
            else:
                hasil = bil1 % bil2
                print(f"{bil1} % {bil2} = {hasil}")
        elif opr in ["^", "**", "pangkat"]:
            hasil = bil1 ** bil2
            print(f"{bil1} ^ {bil2} = {hasil}")

    else:
        print("Operasi tidak tersedia. Pilih +, -, *, /, %, ^, persen, sin, cos, atau tan.")