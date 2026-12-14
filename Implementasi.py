"""Struktur data linear (implementasi sendiri):
DaftarMenu (Array/List), LinkedList, Stack, Queue."""


# ---------- 1. ARRAY / LIST : data menu ----------
class DaftarMenu:
    def __init__(self):
        self.items = []

    def tambah(self, menu):                       # O(1) amortized
        self.items.append(menu)

    def cari(self, id_menu):                      # O(n) linear search
        for m in self.items:
            if m.id_menu == id_menu:
                return m
        return None

    def hapus(self, id_menu):                     # O(n)
        for i, m in enumerate(self.items):
            if m.id_menu == id_menu:
                return self.items.pop(i)
        return None

    def tampil(self):
        for m in self.items:
            print(m)

    def size(self):
        return len(self.items)


# ---------- 2. SINGLY LINKED LIST : riwayat pesanan pelanggan ----------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def prepend(self, data):                      # O(1)
        node = Node(data)
        node.next = self.head
        self.head = node
        self.size += 1

    def append(self, data):                       # O(n)
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node
        self.size += 1

    def search(self, id_pesanan):                 # O(n)
        cur = self.head
        while cur:
            if cur.data.id_pesanan == id_pesanan:
                return cur.data
            cur = cur.next
        return None

    def delete(self, id_pesanan):                                            # O(n)
        cur, prev = self.head, None
        while cur:
            if cur.data.id_pesanan == id_pesanan:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def traverse(self):
        hasil, cur = [], self.head
        while cur:
            hasil.append(cur.data)
            cur = cur.next
        return hasil

    def is_empty(self):
        return self.head is None


# ---------- 3. STACK (LIFO) : riwayat perubahan/pembatalan ----------
class Stack:
    def __init__(self):
        self.data = []

    def push(self, item):                         # O(1)
        self.data.append(item)

    def pop(self):                                # O(1)
        if self.is_empty():
            return None
        return self.data.pop()

    def peek(self):                               # O(1)
        return None if self.is_empty() else self.data[-1]

    def is_empty(self):
        return len(self.data) == 0

    def size(self):
        return len(self.data)


# ---------- 4. QUEUE (FIFO) : antrean pesanan ke dapur ----------
class Queue:
    """Queue berbasis node supaya enqueue dan dequeue sama-sama O(1)."""
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def enqueue(self, item):                      # O(1)
        node = Node(item)
        if self.rear is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        self._size += 1

    def dequeue(self):                            # O(1)
        if self.is_empty():
            return None
        node = self.front
        self.front = node.next
        if self.front is None:
            self.rear = None
        self._size -= 1
        return node.data

    def peek(self):
        return None if self.is_empty() else self.front.data

    def is_empty(self):
        return self.front is None

    def size(self):
        return self._size

    def tampil(self):
        hasil, cur = [], self.front
        while cur:
            hasil.append(cur.data)
            cur = cur.next
        return hasil