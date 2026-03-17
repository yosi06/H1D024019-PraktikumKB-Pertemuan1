import random
import statistics

#fungsi menampilkan judul
def tampil_judul():
    print("===================================")
    print("     PROGRAM DATA NILAI MAHASISWA  ")
    print("===================================")

#fungsi input data mahasiswa
def input_data():
    nama_mahasiswa = []
    nilai_mahasiswa = []

    jumlah = int(input("Masukkan jumlah mahasiswa: "))

    for i in range(jumlah):
        print("\nData Mahasiswa ke-", i+1)

        nama = input("Masukkan nama mahasiswa: ")

        #nilai dibuat random
        nilai = random.randint(50, 100)
        nama_mahasiswa.append(nama)
        nilai_mahasiswa.append(nilai)

    return nama_mahasiswa, nilai_mahasiswa


#fungsi menentukan grade
def hitung_grade(nilai):

    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    else:
        return "D"


#fungsi menampilkan semua data
def tampil_data(nama_mahasiswa, nilai_mahasiswa):

    print("\n==============================")
    print("DAFTAR NILAI MAHASISWA")
    print("==============================")

    for i in range(len(nama_mahasiswa)):

        print("Nama :", nama_mahasiswa[i])
        print("Nilai:", nilai_mahasiswa[i])

        grade = hitung_grade(nilai_mahasiswa[i])
        print("Grade:", grade)

        print("---------------------")


#fungsi statistik nilai
def tampil_statistik(nilai_mahasiswa):

    rata_rata = statistics.mean(nilai_mahasiswa)

    print("\nSTATISTIK NILAI")
    print("----------------")
    print("Rata-rata nilai :", rata_rata)
    print("Nilai tertinggi :", max(nilai_mahasiswa))
    print("Nilai terendah  :", min(nilai_mahasiswa))


#fungsi mahasiswa lulus
def mahasiswa_lulus(nama_mahasiswa, nilai_mahasiswa):

    print("\nDAFTAR MAHASISWA LULUS")
    print("-----------------------")

    for i in range(len(nilai_mahasiswa)):
        if nilai_mahasiswa[i] >= 70:
            print(nama_mahasiswa[i], "- LULUS")


#fungsi mahasiswa tidak lulus
def mahasiswa_tidak_lulus(nama_mahasiswa, nilai_mahasiswa):

    print("\nDAFTAR MAHASISWA TIDAK LULUS")
    print("-----------------------------")

    for i in range(len(nilai_mahasiswa)):
        if nilai_mahasiswa[i] < 70:
            print(nama_mahasiswa[i], "- TIDAK LULUS")


#fungsi menu
def menu(nama_mahasiswa, nilai_mahasiswa):

    while True:

        print("\nMENU PROGRAM")
        print("1. Lihat semua data")
        print("2. Statistik nilai")
        print("3. Mahasiswa lulus")
        print("4. Mahasiswa tidak lulus")
        print("5. Keluar")

        pilihan = input("Masukkan pilihan: ")

        if pilihan == "1":
            tampil_data(nama_mahasiswa, nilai_mahasiswa)
        elif pilihan == "2":
            tampil_statistik(nilai_mahasiswa)
        elif pilihan == "3":
            mahasiswa_lulus(nama_mahasiswa, nilai_mahasiswa)
        elif pilihan == "4":
            mahasiswa_tidak_lulus(nama_mahasiswa, nilai_mahasiswa)
        elif pilihan == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia.")

#program utama
tampil_judul()
nama_mahasiswa, nilai_mahasiswa = input_data()
menu(nama_mahasiswa, nilai_mahasiswa)
print("\nTerima kasih telah menggunakan program ini.")