"""Graph (adjacency list) untuk keterhubungan area restoran, plus BFS dan DFS.

Representasi : adjacency list. HashTable (buatan sendiri) memetakan
               id_area -> list tetangga, tiap tetangga berupa (tujuan, bobot).
Jenis graph  : ditentukan saat dibuat (berarah / tidak, berbobot / tidak).
  - tidak berarah : sisi A-B disimpan dua kali (A->B dan B->A)
  - berarah       : sisi A->B hanya disimpan sekali
  - tidak berbobot: bobot default 1 dan tidak ditampilkan
  - berbobot      : bobot (misal jarak meter) disimpan dan ditampilkan
BFS memakai Queue (FIFO), DFS memakai Stack (LIFO), keduanya buatan sendiri.
"""
from Hash_table import HashTable
from Implementasi import Queue, Stack


class Graph:
    def __init__(self, berarah=False, berbobot=False):
        self.berarah = berarah
        self.berbobot = berbobot
        self.simpul = []                    # urutan simpul (array)
        self.area = HashTable()             # id_area -> objek Area
        self.adj = HashTable()              # id_area -> [(tujuan, bobot), ...]
        self.jumlah_sisi = 0

    def jenis(self):
        arah = "Berarah" if self.berarah else "Tidak berarah"
        bobot = "berbobot" if self.berbobot else "tidak berbobot"
        return f"{arah}, {bobot}"

    # ---------- TAMBAH SIMPUL / SISI ----------
    def tambah_simpul(self, area):
        """O(1) rata-rata. False jika ID sudah ada."""
        if self.adj.ada(area.id_area):
            return False
        self.simpul.append(area.id_area)
        self.area.insert(area.id_area, area)
        self.adj.insert(area.id_area, [])
        return True

    def ada_sisi(self, asal, tujuan):
        tetangga = self.adj.cari(asal)
        if tetangga is None:
            return False
        for t, _ in tetangga:
            if t == tujuan:
                return True
        return False

    def tambah_sisi(self, asal, tujuan, bobot=1):
        """Return: 'ok', 'simpul_tidak_ada', 'sudah_ada', atau 'sendiri'."""
        if not self.adj.ada(asal) or not self.adj.ada(tujuan):
            return "simpul_tidak_ada"
        if asal == tujuan:
            return "sendiri"
        if self.ada_sisi(asal, tujuan):
            return "sudah_ada"
        if not self.berbobot:
            bobot = 1
        self.adj.cari(asal).append((tujuan, bobot))
        if not self.berarah:                # tidak berarah: simpan dua arah
            self.adj.cari(tujuan).append((asal, bobot))
        self.jumlah_sisi += 1
        return "ok"

    def tetangga(self, id_area):
        return self.adj.cari(id_area)

    def nama_area(self, id_area):
        a = self.area.cari(id_area)
        return a.nama if a else "?"

    # ---------- BFS (Queue) ----------
    def bfs(self, awal):
        """Telusuri melebar dari simpul awal. O(V + E)."""
        if not self.adj.ada(awal):
            return None
        hasil = []
        dikunjungi = HashTable()
        antre = Queue()
        dikunjungi.insert(awal, True)
        antre.enqueue(awal)
        while not antre.is_empty():
            v = antre.dequeue()
            hasil.append(v)
            for t, _ in self.adj.cari(v):
                if not dikunjungi.ada(t):
                    dikunjungi.insert(t, True)
                    antre.enqueue(t)
        return hasil

    # ---------- DFS (Stack) ----------
    def dfs(self, awal):
        """Telusuri mendalam dari simpul awal. O(V + E)."""
        if not self.adj.ada(awal):
            return None
        hasil = []
        dikunjungi = HashTable()
        tumpuk = Stack()
        tumpuk.push(awal)
        while not tumpuk.is_empty():
            v = tumpuk.pop()
            if dikunjungi.ada(v):
                continue
            dikunjungi.insert(v, True)
            hasil.append(v)
            # dorong terbalik agar tetangga pertama diproses lebih dulu
            tetangga = self.adj.cari(v)
            for i in range(len(tetangga) - 1, -1, -1):
                if not dikunjungi.ada(tetangga[i][0]):
                    tumpuk.push(tetangga[i][0])
        return hasil

    # ---------- JALUR TERPENDEK (jumlah langkah, berbasis BFS) ----------
    def jalur_terpendek(self, awal, tujuan):
        if not self.adj.ada(awal) or not self.adj.ada(tujuan):
            return None
        induk = HashTable()                 # simpul -> simpul sebelumnya
        induk.insert(awal, None)
        antre = Queue()
        antre.enqueue(awal)
        while not antre.is_empty():
            v = antre.dequeue()
            if v == tujuan:
                break
            for t, _ in self.adj.cari(v):
                if not induk.ada(t):
                    induk.insert(t, v)
                    antre.enqueue(t)
        if not induk.ada(tujuan):
            return []                       # tidak terhubung
        jalur, cur = [], tujuan
        while cur is not None:
            jalur.append(cur)
            cur = induk.cari(cur)
        jalur.reverse()
        return jalur

    # ---------- TAMPIL ----------
    def tampil(self):
        print(f"Jenis graph: {self.jenis()} | Simpul: {len(self.simpul)} "
              f"| Sisi: {self.jumlah_sisi}")
        for v in self.simpul:
            if self.berbobot:
                teks = ", ".join(f"{t}({b})" for t, b in self.adj.cari(v))
            else:
                teks = ", ".join(t for t, _ in self.adj.cari(v))
            print(f"  {v} {self.nama_area(v):<12} -> {teks if teks else '-'}")
