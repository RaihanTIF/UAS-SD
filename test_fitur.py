"""Program restoran: Array/List, Linked List, Stack, Queue, BST, Hash Table, dan Graph.
Alur: pesan -> tinjau (batal sebagian/semua) -> bayar -> antre dapur -> diproses."""
from Fitur_inti import Menu, Area, Pelanggan, Pesanan
from Implementasi import DaftarMenu, LinkedList, Stack, Queue
from Bst import BST
from Hash_table import HashTable
from Graph import Graph


# ---------- fungsi bantu input ----------
def input_angka(pesan, minimum):
    while True:
        try:
            angka = int(input(pesan))
        except ValueError:
            print("Masukkan angka yang valid.")
            continue
        if angka < minimum:
            print(f"Masukkan angka minimal {minimum}.")
            continue
        return angka


def input_ya_tidak(pesan):
    while True:
        jawab = input(pesan).strip().lower()
        if jawab in ("y", "n"):
            return jawab == "y"
        print("Ketik y atau n.")


# ---------- data & struktur ----------
daftar_menu = DaftarMenu()                  # Array/List: daftar menu berurutan
tree_menu = BST()                           # BST: cari menu berdasarkan ID
for m in [Menu("M01", "Nasi Goreng", "Makanan", 20000),
          Menu("M02", "Mie Ayam", "Makanan", 18000),
          Menu("M03", "Es Teh", "Minuman", 5000),
          Menu("M04", "Jus Alpukat", "Minuman", 12000)]:
    daftar_menu.tambah(m)
    tree_menu.insert(m)

# Graph: keterhubungan area restoran (tidak berarah, berbobot = jarak meter)
denah = Graph(berarah=False, berbobot=True)
for a in [Area("A01", "Pintu Masuk"), Area("A02", "Kasir"),
          Area("A03", "Ruang Makan"), Area("A04", "Dapur"),
          Area("A05", "Toilet"), Area("A06", "Teras")]:
    denah.tambah_simpul(a)
for asal, tujuan, jarak in [("A01", "A02", 5), ("A01", "A03", 8),
                            ("A02", "A03", 4), ("A03", "A04", 6),
                            ("A03", "A05", 7), ("A01", "A06", 10)]:
    denah.tambah_sisi(asal, tujuan, jarak)

data_pelanggan = HashTable()                # Hash Table: id -> Pelanggan
riwayat_pelanggan = HashTable()             # Hash Table: id -> LinkedList riwayat
antrean_dapur = Queue()                     # Queue
stack_riwayat = Stack()                     # Stack
nomor_pelanggan = 0


def tampil_pesanan(p):
    nama = data_pelanggan.cari(p.id_pelanggan).nama       # cari lewat Hash Table
    print(f"{nama:<10} | {p}")


# ---------- kelola menu (Array/List + BST harus selalu sama isinya) ----------
def tambah_menu():
    id_menu = input("ID Menu  : ").strip().upper()
    if id_menu == "":
        print("ID tidak boleh kosong.")
        return
    if tree_menu.cari(id_menu) is not None:
        print("ID Menu sudah ada.")
        return
    nama = input("Nama     : ").strip()
    kategori = input("Kategori : ").strip()
    if nama == "" or kategori == "":
        print("Nama dan kategori tidak boleh kosong.")
        return
    harga = input_angka("Harga    : ", 1)
    menu = Menu(id_menu, nama, kategori, harga)
    daftar_menu.tambah(menu)                # masuk ke Array/List
    tree_menu.insert(menu)                  # masuk ke BST
    print("Menu ditambahkan.")


def hapus_menu():
    id_menu = input("ID Menu yang dihapus: ").strip().upper()
    if tree_menu.cari(id_menu) is None:
        print("Menu tidak ditemukan.")
        return
    tree_menu.hapus(id_menu)                # hapus dari BST
    daftar_menu.hapus(id_menu)              # hapus dari Array/List
    print("Menu dihapus.")


def cari_menu():
    id_menu = input("ID Menu yang dicari: ").strip().upper()
    menu = tree_menu.cari(id_menu)          # pencarian lewat BST
    if menu is None:
        print("Menu tidak ditemukan.")
    else:
        print(menu)


def kelola_menu():
    while True:
        print("\n=== KELOLA MENU ===")
        print("1. Tampil menu (Array/List)")
        print("2. Tampil menu terurut ID (BST inorder)")
        print("3. Cari menu berdasarkan ID ")
        print("4. Tambah menu")
        print("5. Hapus menu")
        print("6. Tampil bentuk tree")
        print("7. Tampil traversal")
        print("0. Kembali")
        pilihan = input_angka("Pilih: ", 0)

        if pilihan == 1:
            daftar_menu.tampil()
        elif pilihan == 2:
            tree_menu.tampil_menu_terurut()
        elif pilihan == 3:
            cari_menu()
        elif pilihan == 4:
            tambah_menu()
        elif pilihan == 5:
            hapus_menu()
        elif pilihan == 6:
            tree_menu.tampil_tree()
            print("Jumlah node:", tree_menu.jumlah, "| Tinggi:", tree_menu.tinggi())
        elif pilihan == 7:
            print("Preorder  :", tree_menu.preorder())
            print("Inorder   :", tree_menu.inorder())
            print("Postorder :", tree_menu.postorder())
        elif pilihan == 0:
            return
        else:
            print("Pilihan tidak tersedia.")


# ---------- langkah-langkah per pelanggan ----------
def pilih_menu(pesanan):
    """Pelanggan memilih menu (boleh banyak sekaligus, pisah koma). 0 = selesai."""
    while True:
        print("\n=== PILIH MENU ===")
        for nomor, menu in enumerate(daftar_menu.items, start=1):
            print(f"{nomor}. {menu}")
        print("0. Selesai memilih")
        print("(Boleh lebih dari satu, pisahkan dengan koma. Contoh: 1,3)")

        teks = input("Pilih nomor menu: ")
        try:
            daftar_nomor = [int(x) for x in teks.split(",") if x.strip()]
        except ValueError:
            print("Masukkan angka saja, pisahkan dengan koma.")
            continue
        if not daftar_nomor:
            print("Belum ada nomor yang dimasukkan.")
            continue
        if 0 in daftar_nomor:
            return

        for nomor in daftar_nomor:
            if nomor < 1 or nomor > daftar_menu.size():
                print(f"Nomor {nomor} tidak tersedia, dilewati.")
                continue
            menu_dipilih = daftar_menu.items[nomor - 1]
            jumlah = input_angka(f"Jumlah {menu_dipilih.nama}: ", 1)
            pesanan.tambah_detail(menu_dipilih, jumlah)
            print(f"{menu_dipilih.nama} ditambahkan ke pesanan.")


def tampil_keranjang(pesanan):
    print("\n--- Rincian pesanan ---")
    for i, d in enumerate(pesanan.daftar_detail, start=1):
        nama_menu = tree_menu.cari(d.id_menu).nama        # cari lewat BST
        print(f"{i}. {nama_menu} x{d.jumlah} = Rp{d.subtotal:,}")
    print(f"Total: Rp{pesanan.hitung_total():,}")


def tinjau_pesanan(pesanan):
    """True = lanjut ke pembayaran, False = seluruh pesanan dibatalkan."""
    while True:
        if not pesanan.daftar_detail:
            print("Semua menu sudah dibatalkan.")
            return False

        tampil_keranjang(pesanan)
        print("1. Pesanan benar, lanjut ke pembayaran")
        print("2. Batalkan salah satu menu")
        print("3. Tambah menu lagi")
        print("4. Batalkan semua pesanan")
        pilihan = input_angka("Pilih: ", 1)

        if pilihan == 1:
            return True
        elif pilihan == 2:
            nomor = input_angka("Nomor item yang dibatalkan: ", 1)
            if nomor > len(pesanan.daftar_detail):
                print("Nomor item tidak tersedia.")
                continue
            detail = pesanan.daftar_detail[nomor - 1]
            pesanan.hapus_detail(detail.id_menu)
            stack_riwayat.push(("BATAL_ITEM", pesanan.id_pesanan, detail.id_menu))
            print("Item dibatalkan.")
        elif pilihan == 3:
            pilih_menu(pesanan)
        elif pilihan == 4:
            if input_ya_tidak("Yakin batalkan semua pesanan? (y/n): "):
                return False
        else:
            print("Pilihan tidak tersedia.")


def bayar(pesanan):
    """True = sudah dibayar, False = pembayaran dibatalkan."""
    total = pesanan.hitung_total()
    print(f"\n=== PEMBAYARAN ===\nTotal bayar: Rp{total:,}")
    while True:
        uang = input_angka("Uang diterima (0 = batal bayar): ", 0)
        if uang == 0:
            if input_ya_tidak("Batalkan pesanan? (y/n): "):
                return False
            continue
        if uang < total:
            print(f"Uang kurang Rp{total - uang:,}.")
            continue
        print(f"Pembayaran berhasil. Kembalian: Rp{uang - total:,}")
        return True


def simpan_riwayat(pelanggan, pesanan):
    data_pelanggan.insert(pelanggan.id_pelanggan, pelanggan)        # Hash Table
    riwayat = riwayat_pelanggan.cari(pelanggan.id_pelanggan)
    if riwayat is None:
        riwayat = LinkedList()
        riwayat_pelanggan.insert(pelanggan.id_pelanggan, riwayat)   # Hash Table
    riwayat.append(pesanan)                                         # Linked List


def layani_pelanggan():
    global nomor_pelanggan
    if daftar_menu.size() == 0:
        print("Belum ada menu. Tambahkan menu dulu di Kelola menu.")
        return
    while True:
        nama = input("\nNama pelanggan: ").strip()
        while not nama:
            print("Nama pelanggan tidak boleh kosong.")
            nama = input("Nama pelanggan: ").strip()

        nomor_pelanggan += 1
        pelanggan = Pelanggan(f"P{nomor_pelanggan:02d}", nama)
        pesanan = Pesanan(f"O{nomor_pelanggan:02d}", pelanggan.id_pelanggan)

        pilih_menu(pesanan)

        if not pesanan.daftar_detail:
            print(f"\n{nama} tidak jadi memesan.")
        elif not tinjau_pesanan(pesanan):
            pesanan.ubah_status("Dibatalkan")
            stack_riwayat.push(("BATAL_SEMUA", pesanan.id_pesanan))
            simpan_riwayat(pelanggan, pesanan)
            print(f"\nPesanan {pesanan.id_pesanan} dibatalkan.")
        elif not bayar(pesanan):
            pesanan.ubah_status("Dibatalkan")
            stack_riwayat.push(("BATAL_BAYAR", pesanan.id_pesanan))
            simpan_riwayat(pelanggan, pesanan)
            print(f"\nPembayaran dibatalkan. Pesanan {pesanan.id_pesanan} tidak diproses.")
        else:
            stack_riwayat.push(("BAYAR", pesanan.id_pesanan))
            simpan_riwayat(pelanggan, pesanan)
            antrean_dapur.enqueue(pesanan)                          # Queue
            print(f"\nPesanan {pesanan.id_pesanan} masuk antrean dapur.")

        if not input_ya_tidak("\nLayani pelanggan berikutnya? (y/n): "):
            break


# ---------- dapur, riwayat ----------
def proses_dapur():
    print("\n=== ANTREAN DAPUR (Queue FIFO) ===")
    if antrean_dapur.is_empty():
        print("Tidak ada pesanan di antrean.")
        return

    for p in antrean_dapur.tampil():
        tampil_pesanan(p)

    print("\nDapur memproses (urut masuk):")
    while not antrean_dapur.is_empty():
        p = antrean_dapur.dequeue()
        p.ubah_status("Diproses")
        stack_riwayat.push(("STATUS", p.id_pesanan))
        tampil_pesanan(p)


def tampil_riwayat_stack():
    print("\n=== RIWAYAT PERUBAHAN & PEMBATALAN (Stack LIFO) ===")
    print("Aksi terakhir (peek):", stack_riwayat.peek())
    while not stack_riwayat.is_empty():
        print("Pop :", stack_riwayat.pop())


def tampil_riwayat_pesanan():
    print("\n=== RIWAYAT PESANAN PER PELANGGAN (Linked List) ===")
    if riwayat_pelanggan.kosong():
        print("Belum ada riwayat pesanan.")
    for daftar in riwayat_pelanggan.semua_value():
        for p in daftar.traverse():
            tampil_pesanan(p)


# ---------- cek & validasi status pesanan ----------
def cari_pesanan(id_pesanan):
    """Cari pesanan di riwayat semua pelanggan (Linked List)."""
    for daftar in riwayat_pelanggan.semua_value():
        pesanan = daftar.search(id_pesanan)
        if pesanan is not None:
            return pesanan
    return None


KETERANGAN_STATUS = {
    "Menunggu": "Menunggu giliran di antrean dapur.",
    "Diproses": "Sedang diproses dapur (belum selesai).",
    "Selesai": "Sudah selesai.",
    "Dibatalkan": "Dibatalkan, tidak diproses.",
}


def cek_status_pesanan():
    id_pesanan = input("ID Pesanan (Enter = lihat semua): ").strip().upper()

    if id_pesanan == "":
        if riwayat_pelanggan.kosong():
            print("Belum ada pesanan.")
        for daftar in riwayat_pelanggan.semua_value():
            for p in daftar.traverse():
                tampil_pesanan(p)
        return

    pesanan = cari_pesanan(id_pesanan)
    if pesanan is None:
        print("Pesanan tidak ditemukan.")
        return
    tampil_pesanan(pesanan)
    print("Status:", pesanan.status, "-", KETERANGAN_STATUS[pesanan.status])


def tandai_selesai():
    id_pesanan = input("ID Pesanan yang sudah selesai: ").strip().upper()
    pesanan = cari_pesanan(id_pesanan)

    if pesanan is None:
        print("Pesanan tidak ditemukan.")
    elif pesanan.status == "Selesai":
        print("Pesanan ini sudah selesai sebelumnya.")
    elif pesanan.status == "Dibatalkan":
        print("Pesanan dibatalkan, tidak bisa diselesaikan.")
    elif pesanan.status == "Menunggu":
        print("Pesanan belum diproses dapur. Proses antrean dapur dulu.")
    else:                                   # status "Diproses"
        pesanan.ubah_status("Selesai")
        stack_riwayat.push(("SELESAI", pesanan.id_pesanan))
        print(f"Pesanan {pesanan.id_pesanan} ditandai selesai.")


# ---------- kelola pelanggan (Hash Table) ----------
def cari_pelanggan():
    id_pelanggan = input("ID Pelanggan yang dicari: ").strip().upper()
    pelanggan = data_pelanggan.cari(id_pelanggan)       # search Hash Table
    if pelanggan is None:
        print("Pelanggan tidak ditemukan.")
        return
    print(pelanggan, f"(bucket {data_pelanggan.hash(id_pelanggan)})")
    riwayat = riwayat_pelanggan.cari(id_pelanggan)
    if riwayat is not None:
        for p in riwayat.traverse():
            tampil_pesanan(p)


def hapus_pelanggan():
    id_pelanggan = input("ID Pelanggan yang dihapus: ").strip().upper()
    if data_pelanggan.hapus(id_pelanggan):              # delete Hash Table
        riwayat_pelanggan.hapus(id_pelanggan)
        print("Pelanggan dan riwayatnya dihapus.")
    else:
        print("Pelanggan tidak ditemukan.")


def demo_hash_table():
    """Demo mandiri (tabel terpisah): hash, collision, load factor, resizing."""
    print("\n--- DEMO HASH TABLE (kapasitas awal 5, chaining, batas LF 0.75) ---")
    demo = HashTable(5)
    # urutan dipilih agar terjadi collision (P01 & P06 bentrok di bucket 2
    # saat m=5; P05 & P10 bentrok di bucket 9 saat m=11) dan resizing
    for key in ["P01", "P06", "P02", "P07", "P03", "P05", "P10", "P04"]:
        indeks = demo.hash(key)
        bentrok = demo.tabel[indeks] is not None
        print(f"\nInsert {key} -> hash = {indeks}"
              + ("  (COLLISION, masuk chain bucket yang sama)" if bentrok else ""))
        demo.insert(key, f"Pelanggan {key}")
        print(f"n={demo.jumlah}, m={demo.kapasitas}, "
              f"load factor = {demo.jumlah}/{demo.kapasitas} = {demo.load_factor():.2f}")
    print("\nIsi tabel akhir:")
    demo.tampil_tabel()
    print(f"\nTotal collision: {demo.jumlah_collision} | Total resize: {demo.jumlah_resize}")
    print("Cari P05:", demo.cari("P05"))
    demo.hapus("P05")
    print("Setelah hapus P05, cari P05:", demo.cari("P05"))


def kelola_pelanggan():
    while True:
        print("\n=== KELOLA PELANGGAN  ===")
        print("1. Cari pelanggan berdasarkan ID")
        print("2. Hapus pelanggan")
        print("3. Tampil isi hash table pelanggan")
        print("4. Demo collision, load factor, dan resizing")
        print("0. Kembali")
        pilihan = input_angka("Pilih: ", 0)

        if pilihan == 1:
            cari_pelanggan()
        elif pilihan == 2:
            hapus_pelanggan()
        elif pilihan == 3:
            data_pelanggan.tampil_tabel()
        elif pilihan == 4:
            demo_hash_table()
        elif pilihan == 0:
            return
        else:
            print("Pilihan tidak tersedia.")


# ---------- kelola area restoran (Graph) ----------
def tampil_jalur(jalur):
    return " -> ".join(f"{v} ({denah.nama_area(v)})" for v in jalur)


def tambah_area():
    id_area = input("ID Area  : ").strip().upper()
    if id_area == "":
        print("ID tidak boleh kosong.")
        return
    nama = input("Nama area: ").strip()
    if nama == "":
        print("Nama tidak boleh kosong.")
        return
    if denah.tambah_simpul(Area(id_area, nama)):
        print("Area ditambahkan.")
    else:
        print("ID Area sudah ada.")


def tambah_koneksi():
    asal = input("Dari ID Area  : ").strip().upper()
    tujuan = input("Ke ID Area    : ").strip().upper()
    jarak = input_angka("Jarak (meter): ", 1)
    hasil = denah.tambah_sisi(asal, tujuan, jarak)
    pesan = {
        "ok": "Koneksi ditambahkan.",
        "simpul_tidak_ada": "Salah satu ID Area tidak ditemukan.",
        "sudah_ada": "Koneksi sudah ada.",
        "sendiri": "Area tidak bisa terhubung ke dirinya sendiri.",
    }
    print(pesan[hasil])


def telusuri_area(metode, nama_metode):
    awal = input("Mulai dari ID Area: ").strip().upper()
    hasil = metode(awal)
    if hasil is None:
        print("Area tidak ditemukan.")
    else:
        print(f"{nama_metode}:", tampil_jalur(hasil))


def cari_jalur():
    awal = input("Dari ID Area: ").strip().upper()
    tujuan = input("Ke ID Area  : ").strip().upper()
    jalur = denah.jalur_terpendek(awal, tujuan)
    if jalur is None:
        print("Salah satu ID Area tidak ditemukan.")
    elif not jalur:
        print("Kedua area tidak terhubung.")
    else:
        print("Jalur terpendek:", tampil_jalur(jalur))
        print("Jumlah langkah :", len(jalur) - 1)


def kelola_area():
    while True:
        print("\n=== KELOLA AREA RESTORAN (Graph) ===")
        print("1. Tampil denah (adjacency list)")
        print("2. Tambah area")
        print("3. Tambah koneksi antar area")
        print("4. Telusuri BFS (Queue)")
        print("5. Telusuri DFS (Stack)")
        print("6. Jalur terpendek antar area")
        print("0. Kembali")
        pilihan = input_angka("Pilih: ", 0)

        if pilihan == 1:
            denah.tampil()
        elif pilihan == 2:
            tambah_area()
        elif pilihan == 3:
            tambah_koneksi()
        elif pilihan == 4:
            telusuri_area(denah.bfs, "BFS")
        elif pilihan == 5:
            telusuri_area(denah.dfs, "DFS")
        elif pilihan == 6:
            cari_jalur()
        elif pilihan == 0:
            return
        else:
            print("Pilihan tidak tersedia.")


# ---------- program utama ----------
def main():
    while True:
        print("\n=== MENU UTAMA RESTORAN ===")
        print("1. Layani pelanggan")
        print("2. Kelola menu")
        print("3. Proses antrean dapur")
        print("4. Cek status pesanan")
        print("5. Tandai pesanan selesai")
        print("6. Kelola pelanggan ")
        print("7. Kelola area restoran ")
        print("0. Selesai")
        pilihan = input_angka("Pilih: ", 0)

        if pilihan == 1:
            layani_pelanggan()
        elif pilihan == 2:
            kelola_menu()
        elif pilihan == 3:
            proses_dapur()
        elif pilihan == 4:
            cek_status_pesanan()
        elif pilihan == 5:
            tandai_selesai()
        elif pilihan == 6:
            kelola_pelanggan()
        elif pilihan == 7:
            kelola_area()
        elif pilihan == 0:
            if not antrean_dapur.is_empty():
                proses_dapur()
            tampil_riwayat_stack()
            tampil_riwayat_pesanan()
            break
        else:
            print("Pilihan tidak tersedia.")


main()