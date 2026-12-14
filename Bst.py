"""BST untuk data menu, key = id_menu."""


class NodeBST:
    def __init__(self, menu):
        self.menu = menu
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self):
        self.root = None
        self.jumlah = 0

    # ---------- INSERT ----------
    def insert(self, menu):
        if self.cari(menu.id_menu) is not None:
            return False                      # ID sudah ada
        self.root = self._insert(self.root, menu)
        self.jumlah += 1
        return True

    def _insert(self, node, menu):
        if node is None:
            return NodeBST(menu)
        if menu.id_menu < node.menu.id_menu:
            node.kiri = self._insert(node.kiri, menu)
        else:
            node.kanan = self._insert(node.kanan, menu)
        return node

    # ---------- SEARCH ----------
    def cari(self, id_menu):
        node = self.root
        while node is not None:
            if id_menu == node.menu.id_menu:
                return node.menu
            elif id_menu < node.menu.id_menu:
                node = node.kiri
            else:
                node = node.kanan
        return None

    # ---------- DELETE ----------
    def hapus(self, id_menu):
        if self.cari(id_menu) is None:
            return False
        self.root = self._hapus(self.root, id_menu)
        self.jumlah -= 1
        return True

    def _hapus(self, node, id_menu):
        if id_menu < node.menu.id_menu:
            node.kiri = self._hapus(node.kiri, id_menu)
        elif id_menu > node.menu.id_menu:
            node.kanan = self._hapus(node.kanan, id_menu)
        else:
            # kasus 1 & 2: tidak punya anak / punya 1 anak
            if node.kiri is None:
                return node.kanan
            if node.kanan is None:
                return node.kiri
            # kasus 3: punya 2 anak -> ganti dengan nilai terkecil di kanan
            terkecil = node.kanan
            while terkecil.kiri is not None:
                terkecil = terkecil.kiri
            node.menu = terkecil.menu
            node.kanan = self._hapus(node.kanan, terkecil.menu.id_menu)
        return node

    # ---------- TRAVERSAL ----------
    def preorder(self):                       # root, kiri, kanan
        hasil = []
        self._preorder(self.root, hasil)
        return hasil

    def _preorder(self, node, hasil):
        if node is not None:
            hasil.append(node.menu.id_menu)
            self._preorder(node.kiri, hasil)
            self._preorder(node.kanan, hasil)

    def inorder(self):                        # kiri, root, kanan (terurut)
        hasil = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, node, hasil):
        if node is not None:
            self._inorder(node.kiri, hasil)
            hasil.append(node.menu.id_menu)
            self._inorder(node.kanan, hasil)

    def postorder(self):                      # kiri, kanan, root
        hasil = []
        self._postorder(self.root, hasil)
        return hasil

    def _postorder(self, node, hasil):
        if node is not None:
            self._postorder(node.kiri, hasil)
            self._postorder(node.kanan, hasil)
            hasil.append(node.menu.id_menu)

    # ---------- TAMPIL ----------
    def tampil_menu_terurut(self):
        for id_menu in self.inorder():
            print(self.cari(id_menu))

    def tampil_tree(self):
        """Tree diputar 90 derajat: kanan di atas, kiri di bawah."""
        if self.root is None:
            print("(tree kosong)")
        else:
            self._tampil_tree(self.root, 0)

    def _tampil_tree(self, node, level):
        if node is not None:
            self._tampil_tree(node.kanan, level + 1)
            print("      " * level + node.menu.id_menu)
            self._tampil_tree(node.kiri, level + 1)

    def tinggi(self):
        return self._tinggi(self.root)

    def _tinggi(self, node):
        if node is None:
            return 0
        return 1 + max(self._tinggi(node.kiri), self._tinggi(node.kanan))