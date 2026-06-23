import csv
from collections import deque

PASIEN_FILE = "pasien.csv"
ANTRIAN_FILE = "antrian.csv"

# ==========================
# LOAD DATA PASIEN
# ==========================
def load_pasien():
    pasien = {}

    try:
        with open(PASIEN_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                pasien[row['id']] = {
                    'nama': row['nama'],
                    'umur': row['umur'],
                    'keluhan': row['keluhan']
                }

    except FileNotFoundError:
        pass

    return pasien


# ==========================
# SAVE DATA PASIEN
# ==========================
def save_pasien(pasien):
    with open(PASIEN_FILE, mode='w', newline='', encoding='utf-8') as file:

        fieldnames = ['id', 'nama', 'umur', 'keluhan']

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for pid, data in pasien.items():
            writer.writerow({
                'id': pid,
                'nama': data['nama'],
                'umur': data['umur'],
                'keluhan': data['keluhan']
            })


# ==========================
# LOAD ANTRIAN
# ==========================
def load_antrian():
    antrian = deque()

    try:
        with open(ANTRIAN_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                antrian.append(row['id_pasien'])

    except FileNotFoundError:
        pass

    return antrian


# ==========================
# SAVE ANTRIAN
# ==========================
def save_antrian(antrian):

    with open(ANTRIAN_FILE, mode='w', newline='', encoding='utf-8') as file:

        fieldnames = ['nomor_antrian', 'id_pasien']

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        nomor = 1

        for pasien in antrian:
            writer.writerow({
                'nomor_antrian': nomor,
                'id_pasien': pasien
            })

            nomor += 1


# ==========================
# CREATE
# ==========================
def tambah_pasien():

    pasien = load_pasien()

    pid = input("ID Pasien : ")

    if pid in pasien:
        print("ID sudah ada!")
        return

    nama = input("Nama     : ")
    umur = input("Umur     : ")
    keluhan = input("Keluhan  : ")

    pasien[pid] = {
        'nama': nama,
        'umur': umur,
        'keluhan': keluhan
    }

    save_pasien(pasien)

    print("Data berhasil ditambahkan.")


# ==========================
# READ
# ==========================
def lihat_pasien():

    pasien = load_pasien()

    if not pasien:
        print("Data kosong.")
        return

    print("\n===== DATA PASIEN =====")

    for pid, data in pasien.items():

        print(
            pid,
            data['nama'],
            data['umur'],
            data['keluhan']
        )


# ==========================
# UPDATE
# ==========================
def ubah_pasien():

    pasien = load_pasien()

    pid = input("Masukkan ID Pasien : ")

    if pid not in pasien:
        print("Pasien tidak ditemukan.")
        return

    nama = input("Nama baru : ")
    umur = input("Umur baru : ")
    keluhan = input("Keluhan baru : ")

    pasien[pid] = {
        'nama': nama,
        'umur': umur,
        'keluhan': keluhan
    }

    save_pasien(pasien)

    print("Data berhasil diubah.")


# ==========================
# DELETE
# ==========================
def hapus_pasien():

    pasien = load_pasien()

    pid = input("Masukkan ID Pasien : ")

    if pid not in pasien:
        print("Pasien tidak ditemukan.")
        return

    del pasien[pid]

    save_pasien(pasien)

    print("Data berhasil dihapus.")


# ==========================
# SEARCHING
# ==========================
def cari_pasien():

    pasien = load_pasien()

    keyword = input("Masukkan nama pasien : ").lower()

    ditemukan = False

    for pid, data in pasien.items():

        if keyword in data['nama'].lower():

            print(
                pid,
                data['nama'],
                data['umur'],
                data['keluhan']
            )

            ditemukan = True

    if not ditemukan:
        print("Pasien tidak ditemukan.")


# ==========================
# SORTING
# ==========================
def urutkan_pasien():

    pasien = load_pasien()

    data = []

    for pid, info in pasien.items():
        data.append({
            'id': pid,
            'nama': info['nama'],
            'umur': info['umur'],
            'keluhan': info['keluhan']
        })

    data.sort(key=lambda x: x['nama'])

    print("\n===== DATA TERURUT =====")

    for p in data:

        print(
            p['id'],
            p['nama'],
            p['umur'],
            p['keluhan']
        )


# ==========================
# TAMBAH ANTRIAN (QUEUE)
# ==========================
def tambah_antrian():

    pasien = load_pasien()

    pid = input("Masukkan ID Pasien : ")

    if pid not in pasien:
        print("Pasien tidak ditemukan.")
        return

    antrian = load_antrian()

    antrian.append(pid)

    save_antrian(antrian)

    print("Pasien masuk antrian.")


# ==========================
# LIHAT ANTRIAN
# ==========================
def lihat_antrian():

    pasien = load_pasien()

    antrian = load_antrian()

    if not antrian:
        print("Antrian kosong.")
        return

    print("\n===== ANTRIAN =====")

    nomor = 1

    for pid in antrian:

        print(
            nomor,
            pid,
            pasien[pid]['nama']
        )

        nomor += 1


# ==========================
# PANGGIL ANTRIAN
# ==========================
def panggil_pasien():

    pasien = load_pasien()

    antrian = load_antrian()

    if not antrian:
        print("Antrian kosong.")
        return

    pid = antrian.popleft()

    save_antrian(antrian)

    print("\nPasien Dipanggil")
    print("ID :", pid)
    print("Nama :", pasien[pid]['nama'])


# ==========================
# MENU
# ==========================
while True:

    print("""
=============================
SISTEM ANTRIAN KLINIK
=============================
1. Tambah Pasien
2. Lihat Pasien
3. Ubah Pasien
4. Hapus Pasien
5. Cari Pasien
6. Urutkan Pasien
7. Tambah Antrian
8. Lihat Antrian
9. Panggil Pasien
0. Keluar
=============================
""")

    pilihan = input("Pilih Menu : ")

    if pilihan == "1":
        tambah_pasien()

    elif pilihan == "2":
        lihat_pasien()

    elif pilihan == "3":
        ubah_pasien()

    elif pilihan == "4":
        hapus_pasien()

    elif pilihan == "5":
        cari_pasien()

    elif pilihan == "6":
        urutkan_pasien()

    elif pilihan == "7":
        tambah_antrian()

    elif pilihan == "8":
        lihat_antrian()

    elif pilihan == "9":
        panggil_pasien()

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia.")