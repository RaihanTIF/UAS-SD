"""Poin 7: pengukuran waktu insert, search, dan delete.
Hasil = rata-rata waktu per operasi dalam mikrodetik (us)."""
import io
import random
import time
from contextlib import redirect_stdout

from Fitur_inti import Menu, Pesanan
from Implementasi import DaftarMenu, LinkedList
from Bst import BST
from Hash_table import HashTable

UKURAN = [100, 1000, 10000]    # jumlah data yang diuji
JUMLAH_UJI = 100               # banyak search dan delete yang diukur
ULANG = 3                      # tiap pengukuran diulang, diambil yang tercepat


# ---------- cara mengisi tiap struktur data ----------
def isi_list(data):
    s = DaftarMenu()
    for x in data:
        s.tambah(x)
    return s


def isi_linked(data):
    s = LinkedList()
    for x in data:
        s.append(x)
    return s


def isi_bst(data):
    s = BST()
    for x in data:
        s.insert(x)
    return s


def isi_hash(data):
    s = HashTable()
    with redirect_stdout(io.StringIO()):       # sembunyikan pesan [RESIZE]
        for x in data:
            s.insert(x.id_menu, x)
    return s


# (nama, jenis data, cara isi, nama method cari, nama method hapus, teori insert/search/delete)
STRUKTUR = [
    ("Array/List", "menu", isi_list, "cari", "hapus", ("O(1)", "O(n)", "O(n)")),
    ("Linked List", "pesanan", isi_linked, "search", "delete", ("O(n)", "O(n)", "O(n)")),
    ("BST", "menu", isi_bst, "cari", "hapus", ("O(log n)", "O(log n)", "O(log n)")),
    ("Hash Table", "menu", isi_hash, "cari", "hapus", ("O(1)", "O(1)", "O(1)")),
]


# ---------- pengukuran ----------
def hitung_waktu(fungsi):
    """Jalankan fungsi beberapa kali, kembalikan waktu tercepat (detik)."""
    terbaik = None
    for _ in range(ULANG):
        mulai = time.perf_counter()
        fungsi()
        selesai = time.perf_counter() - mulai
        if terbaik is None or selesai < terbaik:
            terbaik = selesai
    return terbaik


def ukur(isi, nama_cari, nama_hapus, data, kunci):
    """Return (insert, search, delete) dalam mikrodetik per operasi."""
    # INSERT: waktu mengisi seluruh data, dibagi jumlah data
    insert = hitung_waktu(lambda: isi(data)) / len(data)

    # SEARCH: cari semua key uji
    s = isi(data)
    cari = getattr(s, nama_cari)

    def cari_semua():
        for k in kunci:
            cari(k)
    search = hitung_waktu(cari_semua) / len(kunci)

    # DELETE: struktur dibuat baru tiap ulang supaya adil
    terbaik = None
    for _ in range(ULANG):
        hapus = getattr(isi(data), nama_hapus)
        mulai = time.perf_counter()
        for k in kunci:
            hapus(k)
        selesai = time.perf_counter() - mulai
        if terbaik is None or selesai < terbaik:
            terbaik = selesai
    delete = terbaik / len(kunci)

    return insert * 1e6, search * 1e6, delete * 1e6


def main():
    random.seed(42)
    hasil = {}                                 # hasil[nama][n] = (insert, search, delete)

    for nama, jenis, isi, nama_cari, nama_hapus, _ in STRUKTUR:
        hasil[nama] = {}
        for n in UKURAN:
            urutan = list(range(n))
            random.shuffle(urutan)             # data acak supaya BST tidak miring
            if jenis == "menu":
                data = [Menu(f"M{i:05d}", "x", "x", 1000) for i in urutan]
                kunci = [f"M{i:05d}" for i in random.sample(range(n), JUMLAH_UJI)]
            else:
                data = [Pesanan(f"O{i:05d}", "P01") for i in urutan]
                kunci = [f"O{i:05d}" for i in random.sample(range(n), JUMLAH_UJI)]
            hasil[nama][n] = ukur(isi, nama_cari, nama_hapus, data, kunci)
            print(f"{nama} n={n} selesai")

    print("\nPrediksi teori kalau n naik 10x: O(1) = 1x | O(log n) = 1,3x | O(n) = 10x")
    for indeks, judul in enumerate(["INSERT", "SEARCH", "DELETE"]):
        print(f"\n{judul} (mikrodetik per operasi)")
        print(f"{'Struktur':<14}" + "".join(f"{n:>10}" for n in UKURAN) + "   naik x   teori")
        for nama, _, _, _, _, teori in STRUKTUR:
            nilai = [hasil[nama][n][indeks] for n in UKURAN]
            naik = nilai[-1] / nilai[-2]       # dari 1.000 ke 10.000 data
            print(f"{nama:<14}" + "".join(f"{v:>10.2f}" for v in nilai)
                  + f"{naik:>8.1f}x   {teori[indeks]}")

    buat_grafik(hasil)


def buat_grafik(hasil):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nGrafik dilewati. Pasang dulu: pip install matplotlib")
        return

    _, sumbu = plt.subplots(1, 3, figsize=(15, 4.5))
    for indeks, judul in enumerate(["Insert", "Search", "Delete"]):
        for nama in hasil:
            sumbu[indeks].plot(UKURAN, [hasil[nama][n][indeks] for n in UKURAN],
                               marker="o", label=nama)
        sumbu[indeks].set_title(judul)
        sumbu[indeks].set_xlabel("Jumlah data (n)")
        sumbu[indeks].set_ylabel("Mikrodetik per operasi")
        sumbu[indeks].set_xscale("log")
        sumbu[indeks].set_yscale("log")
        sumbu[indeks].legend()
    plt.tight_layout()
    plt.savefig("grafik_waktu.png", dpi=150)
    print("\nGrafik disimpan: grafik_waktu.png")


main()