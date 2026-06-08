import os

from src.compressor import Compressor
from src.decompressor import Decompressor


def compression_ratio(original_size, compressed_size):

    return round(
        (compressed_size / original_size) * 100,
        2
    )


def create_directories():

    folders = [
        "compressed_files",
        "decompressed_files",
        "outputs"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)


def save_report(
        original,
        compressed,
        ratio,
        codes
):

    with open(
            "outputs/report.txt",
            "w",
            encoding="utf-8"
    ) as file:

        file.write(
            "===== COMPRESSION REPORT =====\n\n"
        )

        file.write(
            f"Original Size: {original:.2f} bytes\n"
        )

        file.write(
            f"Compressed Size: {compressed:.2f} bytes\n"
        )

        file.write(
            f"Compression Ratio: {ratio}%\n\n"
        )

        file.write(
            "===== HUFFMAN CODES =====\n"
        )

        for char, code in codes.items():

            file.write(
                f"{repr(char)} -> {code}\n"
            )


def main():

    create_directories()

    input_file = "input_files/sample.txt"

    compressed_file = (
        "compressed_files/compressed.bin"
    )

    decompressed_file = (
        "decompressed_files/decompressed.txt"
    )

    compressor = Compressor()

    (
        original_size,
        compressed_size,
        codes,
        reverse_codes
    ) = compressor.compress(
        input_file,
        compressed_file
    )

    decompressor = Decompressor()

    decompressor.decompress(
        compressed_file,
        decompressed_file,
        reverse_codes
    )

    ratio = compression_ratio(
        original_size,
        compressed_size
    )

    print("\n===== COMPRESSION REPORT =====")
    print(
        f"Original Size: "
        f"{original_size:.2f} bytes"
    )

    print(
        f"Compressed Size: "
        f"{compressed_size:.2f} bytes"
    )

    print(
        f"Compression Ratio: "
        f"{ratio}%"
    )

    print("\n===== HUFFMAN CODES =====")

    for char, code in codes.items():

        print(
            f"{repr(char)} -> {code}"
        )

    save_report(
        original_size,
        compressed_size,
        ratio,
        codes
    )

    print(
        "\nReport saved to outputs/report.txt"
    )


if __name__ == "__main__":
    main()