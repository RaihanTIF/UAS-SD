"""Kelas entitas: Menu, Area, Pelanggan, DetailPesanan, Pesanan."""
from datetime import date


class Area:
    """Satu area/ruangan restoran (simpul pada Graph)."""
    def __init__(self, id_area, nama):
        self.id_area = id_area
        self.nama = nama

    def __str__(self):
        return f"[{self.id_area}] {self.nama}"


class Menu:
    def __init__(self, id_menu, nama, kategori, harga):
        self.id_menu = id_menu
        self.nama = nama
        self.kategori = kategori
        self.harga = harga

    def __str__(self):
        return f"[{self.id_menu}] {self.nama:<18} {self.kategori:<8} Rp{self.harga:,}"


class Pelanggan:
    def __init__(self, id_pelanggan, nama, ):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
      

    def __str__(self):
        return f"[{self.id_pelanggan}] {self.nama} "


class DetailPesanan:
    def __init__(self, id_pesanan, id_menu, jumlah, harga_satuan):
        self.id_pesanan = id_pesanan
        self.id_menu = id_menu
        self.jumlah = jumlah
        self.harga_satuan = harga_satuan
        self.subtotal = jumlah * harga_satuan

    def __str__(self):
        return (f"ID Menu {self.id_menu} | Jumlah {self.jumlah} | "
                f"Harga Rp{self.harga_satuan:,} | "
                f"Subtotal Rp{self.subtotal:,}")


class Pesanan:
    STATUS = ("Menunggu", "Diproses", "Siap", "Selesai", "Dibatalkan")

    def __init__(self, id_pesanan, id_pelanggan, tanggal=None):
        self.id_pesanan = id_pesanan
        self.id_pelanggan = id_pelanggan
        self.tanggal = tanggal or date.today().isoformat()
        self.status = "Menunggu"
        self.daftar_detail = []

    def tambah_detail(self, menu, jumlah):
        for d in self.daftar_detail:
            if d.id_menu == menu.id_menu:
                d.jumlah += jumlah
                d.subtotal = d.jumlah * menu.harga
                return
        self.daftar_detail.append(
            DetailPesanan(self.id_pesanan, menu.id_menu, jumlah, menu.harga))

    def hitung_total(self):
        return sum(d.subtotal for d in self.daftar_detail)

    def ubah_status(self, status_baru):
        if status_baru not in Pesanan.STATUS:
            raise ValueError("Status tidak valid")
        self.status = status_baru

    def __str__(self):
        return (f"Pesanan {self.id_pesanan} | Pelanggan {self.id_pelanggan} | "
                f"{self.tanggal} | {self.status} | Total Rp{self.hitung_total():,}")

    def hapus_detail(self, id_menu):
            for i, d in enumerate(self.daftar_detail):
                if d.id_menu == id_menu:
                    self.daftar_detail.pop(i)
                    return True
            return False

