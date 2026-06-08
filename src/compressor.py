# Compressor module placeholder
from src.huffman import HuffmanTree


class Compressor:

    def __init__(self):
        self.huffman = HuffmanTree()

    def compress(self, input_file, output_file):

        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()

        frequency = self.huffman.build_frequency_table(text)

        heap = self.huffman.build_heap(frequency)

        root = self.huffman.build_tree(heap)

        self.huffman.generate_codes(root)

        encoded_text = ""

        for char in text:
            encoded_text += self.huffman.codes[char]

        with open(output_file, "w") as file:
            file.write(encoded_text)

        return (
            len(text.encode()),
            len(encoded_text) / 8,
            self.huffman.codes,
            self.huffman.reverse_codes
        )