class NodeHash:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    BATAS_LOAD_FACTOR = 0.75

    def __init__(self, kapasitas=5):
        self.kapasitas = kapasitas                  # m
        self.jumlah = 0                             # n
        self.tabel = [None] * kapasitas             # array of bucket (head chain)
        self.jumlah_resize = 0
        self.jumlah_collision = 0                   # collision sejak dibuat

    # ---------- FUNGSI HASH ----------
    def hash(self, key):
        """Polynomial rolling hash: sum(ord(c) * 31^i) mod m."""
        nilai = 0
        pangkat = 1
        for c in str(key):
            nilai += ord(c) * pangkat
            pangkat *= 31
        return nilai % self.kapasitas

    # ---------- LOAD FACTOR ----------
    def load_factor(self):
        return self.jumlah / self.kapasitas         # n / m

    # ---------- INSERT ----------
    def insert(self, key, value):
        """Tambah data. Jika key sudah ada, value diperbarui. O(1) rata-rata."""
        indeks = self.hash(key)
        cur = self.tabel[indeks]
        while cur:                                  # cek key sudah ada?
            if cur.key == key:
                cur.value = value
                return False                        # update, bukan data baru
            cur = cur.next

        node = NodeHash(key, value)
        if self.tabel[indeks] is not None:          # bucket sudah terisi
            self.jumlah_collision += 1
        node.next = self.tabel[indeks]              # sisipkan di depan chain
        self.tabel[indeks] = node
        self.jumlah += 1

        if self.load_factor() > HashTable.BATAS_LOAD_FACTOR:
            self._resize()
        return True

    # ---------- SEARCH ----------
    def cari(self, key):
        """Return value atau None. O(1) rata-rata, O(n) terburuk."""
        cur = self.tabel[self.hash(key)]
        while cur:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def ada(self, key):
        cur = self.tabel[self.hash(key)]
        while cur:
            if cur.key == key:
                return True
            cur = cur.next
        return False

    # ---------- DELETE ----------
    def hapus(self, key):
        indeks = self.hash(key)
        cur, prev = self.tabel[indeks], None
        while cur:
            if cur.key == key:
                if prev:
                    prev.next = cur.next
                else:
                    self.tabel[indeks] = cur.next
                self.jumlah -= 1
                return True
            prev, cur = cur, cur.next
        return False

    # ---------- RESIZING ----------
    def _resize(self):
        kapasitas_lama = self.kapasitas
        tabel_lama = self.tabel
        self.kapasitas = kapasitas_lama * 2 + 1     # ganda (+1 agar tidak genap)
        self.tabel = [None] * self.kapasitas
        self.jumlah = 0
        self.jumlah_resize += 1
        for head in tabel_lama:                     # rehash semua data
            cur = head
            while cur:
                indeks = self.hash(cur.key)         # indeks baru (m berubah)
                baru = NodeHash(cur.key, cur.value)
                baru.next = self.tabel[indeks]
                self.tabel[indeks] = baru
                self.jumlah += 1
                cur = cur.next
        print(f"[RESIZE] kapasitas {kapasitas_lama} -> {self.kapasitas} "
              f"| n={self.jumlah} | load factor={self.load_factor():.2f}")

    # ---------- ITERASI / TAMPIL ----------
    def semua_item(self):
        """List (key, value) seluruh isi tabel."""
        hasil = []
        for head in self.tabel:
            cur = head
            while cur:
                hasil.append((cur.key, cur.value))
                cur = cur.next
        return hasil

    def semua_value(self):
        return [v for _, v in self.semua_item()]

    def kosong(self):
        return self.jumlah == 0

    def tampil_tabel(self):
        """Tampilkan isi tiap bucket beserta chain-nya."""
        print(f"Kapasitas (m) = {self.kapasitas} | Jumlah (n) = {self.jumlah} "
              f"| Load factor = {self.load_factor():.2f}")
        for i, head in enumerate(self.tabel):
            rantai, cur = [], head
            while cur:
                rantai.append(str(cur.key))
                cur = cur.next
            tanda = "  <-- COLLISION" if len(rantai) > 1 else ""
            isi = " -> ".join(rantai) if rantai else "(kosong)"
            print(f"  [{i:>2}] {isi}{tanda}")