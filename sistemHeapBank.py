import os
from playsound import playsound

class SistemHeapBank:
    def __init__(self):
        self.data = []
        self.last = -1

    def isEmpty(self):
        return self.last == -1

    def left(self, i):
        return 2 * i + 1

    def right(self, i):
        return 2 * i + 2

    def parent(self, i):
        return (i - 1) // 2

    def lastChild(self, i):
        left = self.left(i)
        right = self.right(i)
        terkecil = left
        if right <= self.last and self.data[right] < self.data[left]:
            terkecil = right
        return terkecil

    def swap(self, i, j):
        self.data[i], self.data[j] = self.data[j], self.data[i]

    def shiftUp(self, i):
        if i > 0:
            parent = self.parent(i)
            if self.data[i] < self.data[parent]:
                self.swap(i, parent)
                self.shiftUp(parent)

    def shiftDown(self, i):
        left = self.left(i)
        if left <= self.last:
            terkecil = self.lastChild(i)
            if self.data[terkecil] < self.data[i]:
                self.swap(i, terkecil)
                self.shiftDown(terkecil)

    def add(self, label, prioritas):
        self.last += 1
        if self.last < len(self.data):
            self.data[self.last] = (prioritas, label)
        else:
            self.data += [(prioritas, label)]
        self.shiftUp(self.last)

    def remove(self):
        if not self.isEmpty():
            root = self.data[0]
            self.data[0] = self.data[self.last]
            self.last -= 1
            self.shiftDown(0)
            return root


#panggil suara
def call(meja, nomor):
    path = f"sounds/meja{meja}_{nomor}.mp3"
    if os.path.exists(path):
        print("Sedang memutar suara...")
        playsound(path)
    else:
        print(f"[PERINGATAN] File suara tidak ditemukan: {path}")


# Program utama
heap = SistemHeapBank()
meja1_jumlah = 0
meja2_jumlah = 0
nomorAntrianMeja1 = "Kosong"
nomorAntrianMeja2 = "Kosong"
program = True

while program:
    print("\n" + "====== ANTRIAN NASABAH ======".center(52))
    print("\n" + "-" * 52)
    print("| {:<10} | {:<10} | {:<22} |".format("Meja 1", "Meja 2", "Nomor Selanjutnya"))
    print("-" * 52)

    if not heap.isEmpty():
        nextNomor = heap.data[0][1]
    else:
        nextNomor = "-"

    print("| {:<10} | {:<10} | {:<22} |".format(nomorAntrianMeja1, nomorAntrianMeja2, nextNomor))
    print("-" * 52)

    print("\n--- MENU ---")
    print("1. Tambah Antrian Bisnis")
    print("2. Tambah Antrian Personal")
    print("3. Meja 1 Memanggil")
    print("4. Meja 2 Memanggil")
    print("5. Keluar")

    try:
        pilihan = int(input("Pilih Menu(1-5): "))
    except ValueError:
        print("Input tidak valid. Harap masukan angka(1-5).")
        continue

    if pilihan == 5:
        print("Terima kasih!")
        break

    elif pilihan == 1:
        meja1_jumlah += 1
        kode = f"B{meja1_jumlah:03d}"
        heap.add(kode, 1)
        print(f"Nomor antrian: {kode}")

    elif pilihan == 2:
        meja2_jumlah += 1
        kode = f"P{meja2_jumlah:03d}"
        heap.add(kode, 2)
        print(f"Nomor antrian: {kode}")

    elif pilihan == 3:
        if not heap.isEmpty():
            priority, idPelanggan = heap.remove()
            nomorAntrianMeja1 = idPelanggan
            print(f"Meja 1: {nomorAntrianMeja1}")
            call(1, nomorAntrianMeja1)
        else:
            nomorAntrianMeja1 = "Kosong"
            print("Antrian kosong untuk Meja 1.")

    elif pilihan == 4:
        if not heap.isEmpty():
            priority, idPelanggan = heap.remove()
            nomorAntrianMeja2 = idPelanggan
            print(f"Meja 2: {nomorAntrianMeja2}")
            call(2, nomorAntrianMeja2)
        else:
            nomorAntrianMeja2 = "Kosong"
            print("Antrian kosong untuk Meja 2.")

    else:
        print("Pilihan tidak tersedia. Silakan pilih angka antara 1 sampai 5.")
