# Huffman module placeholder
import heapq
from collections import Counter


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


class HuffmanTree:

    def __init__(self):
        self.codes = {}
        self.reverse_codes = {}

    def build_frequency_table(self, text):
        return Counter(text)

    def build_heap(self, frequency):
        heap = []

        for char, freq in frequency.items():
            heapq.heappush(heap, Node(char, freq))

        return heap

    def build_tree(self, heap):

        while len(heap) > 1:

            left = heapq.heappop(heap)
            right = heapq.heappop(heap)

            merged = Node(None, left.freq + right.freq)

            merged.left = left
            merged.right = right

            heapq.heappush(heap, merged)

        return heap[0]

    def generate_codes(self, root, current_code=""):

        if root is None:
            return

        if root.char is not None:

            if current_code == "":
                current_code = "0"

            self.codes[root.char] = current_code
            self.reverse_codes[current_code] = root.char
            return

        self.generate_codes(root.left, current_code + "0")
        self.generate_codes(root.right, current_code + "1")