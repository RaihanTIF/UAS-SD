# Program Manajemen Restoran

Program sederhana berbasis Python untuk mengelola menu, pelanggan, pesanan, pembayaran, antrean dapur, riwayat pesanan, dan area restoran. Proyek ini dibuat untuk menerapkan beberapa struktur data dalam satu program.

## Fitur Program

- **Kelola menu:** menampilkan, menambah, menghapus, dan mencari menu berdasarkan ID.
- **Pemesanan:** pelanggan bisa memilih beberapa menu, menentukan jumlah, meninjau pesanan, menambah item, atau membatalkan sebagian/seluruh pesanan.
- **Pembayaran:** memeriksa jumlah uang yang diterima dan menghitung kembalian.
- **Antrean dapur:** pesanan yang sudah dibayar masuk ke antrean untuk diproses.
- **Status pesanan:** melihat status pesanan dan menandai pesanan yang sudah diproses sebagai selesai.
- **Kelola pelanggan:** mencari dan menghapus data pelanggan serta melihat riwayat pesanannya.
- **Kelola area restoran:** menambah area dan koneksi, melihat denah, melakukan penelusuran BFS/DFS, serta mencari jalur dengan jumlah langkah paling sedikit.
- **Demo Hash Table:** memperlihatkan collision, load factor, dan resizing.
- **Pengukuran waktu:** membandingkan waktu insert, search, dan delete pada beberapa struktur data.

## Struktur Data yang Digunakan

| Struktur data | Penggunaan dalam program |
|---|---|
| Array/List | Menyimpan dan menampilkan daftar menu. |
| Linked List | Menyimpan riwayat pesanan setiap pelanggan. |
| Stack (LIFO) | Menyimpan riwayat perubahan dan pembatalan pesanan. |
| Queue (FIFO) | Mengatur antrean pesanan yang akan diproses dapur. |
| Binary Search Tree (BST) | Menyimpan dan mencari menu berdasarkan ID, serta menampilkan traversal. |
| Hash Table | Menyimpan data pelanggan, riwayat pelanggan, dan data pendukung Graph. |
| Graph | Menggambarkan hubungan antararea restoran dengan jarak sebagai bobot. |

## Daftar File

| File | Keterangan |
|---|---|
| `test_fitur.py` | Program utama untuk menjalankan menu dan fitur restoran. |
| `Fitur_inti.py` | Berisi kelas `Menu`, `Area`, `Pelanggan`, `DetailPesanan`, dan `Pesanan`. |
| `Implementasi.py` | Implementasi Array/List, Linked List, Stack, dan Queue. |
| `Bst.py` | Implementasi Binary Search Tree untuk data menu. |
| `Hash_table.py` | Implementasi Hash Table dengan chaining dan resizing. |
| `Graph.py` | Implementasi Graph serta algoritma BFS, DFS, dan pencarian jalur. |
| `Pengukuran_waktu.py` | Program untuk mengukur waktu operasi struktur data dan membuat grafik. |

> **Catatan:** Nama file harus sesuai dengan nama modul yang dipanggil pada perintah `import` di dalam kode. Jika nama file yang kamu punya masih memiliki tambahan seperti `(1)`, ubah menjadi nama pada tabel di atas.

## Cara Menjalankan

1. Pastikan Python sudah terpasang.
2. Simpan semua file `.py` dalam satu folder.
3. Pastikan nama file sudah sesuai dengan bagian **Daftar File**.
4. Buka terminal atau command prompt pada folder proyek.
5. Jalankan program utama:

   ```bash
   python test_fitur.py
   ```

## Menjalankan Pengukuran Waktu

Untuk membandingkan waktu operasi Array/List, Linked List, BST, dan Hash Table, jalankan:

```bash
python Pengukuran_waktu.py
```

Program menguji ukuran data 100, 1.000, dan 10.000. Hasil pengukuran ditampilkan di terminal. Program juga mencoba menyimpan grafik ke file `grafik_waktu.png`.

Agar grafik bisa dibuat, instal `matplotlib` terlebih dahulu:

```bash
pip install matplotlib
```

Jika `matplotlib` belum terpasang, pengukuran tetap berjalan tetapi grafik akan dilewati.

## Alur Pemesanan

1. Pelanggan memasukkan nama dan memilih menu.
2. Pelanggan meninjau keranjang, lalu bisa melanjutkan pembayaran, menambah menu, atau membatalkan pesanan.
3. Jika pembayaran berhasil, pesanan disimpan ke riwayat pelanggan dan masuk ke antrean dapur.
4. Dapur memproses pesanan berdasarkan urutan masuk (FIFO).
5. Status pesanan dapat diperiksa dan diubah menjadi selesai setelah diproses.

## Catatan

- Data program disimpan selama program berjalan. Belum ada penyimpanan permanen ke database atau file.
- Status pesanan yang digunakan pada alur program antara lain `Menunggu`, `Diproses`, `Selesai`, dan `Dibatalkan`.
- Fitur jalur terpendek pada Graph mencari jalur dengan jumlah langkah paling sedikit menggunakan BFS; bobot jarak disimpan dan ditampilkan pada denah.
