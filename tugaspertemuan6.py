while True:
    print("Menu")
    print("1. A pangkat B")
    print("2. Hitung deret")
    print("0. Keluar")

    pilihan = int(input("Pilih: "))

    if pilihan == 0:
        print("Keluar")
        break

    elif pilihan == 1:
        A = int(input("Masukkan suatu bilangan bulat: "))
        B = int(input("Masukkan pangkat yang diinginkan: "))

        hasil = 1
        for i in range(1, B + 1):
            hasil *= A
            print(f"Hasil {A} pangkat {i} adalah {hasil}")

    elif pilihan == 2:
        N = int(input("Masukkan N: "))

        hasil = 0

        p1, p2 = 1, 2
        q1, q2 = 1, 3

        for i in range(N):
            if i == 0:
                pembilang = 1
                penyebut = 1
            elif i == 1:
                pembilang = 2
                penyebut = 3
            else:
                p_next = p1 + p2
                p1, p2 = p2, p_next

                q_next = q1 + q2
                q1, q2 = q2, q_next

                pembilang = p2
                penyebut = q2

            suku = pembilang / penyebut

            if i % 2 == 0:
                hasil += suku
            else:
                hasil -= suku

        print("Hasil:", round(hasil, 7))

    else:
        print("Pilihan tidak valid")