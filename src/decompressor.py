# Decompressor module placeholder
class Decompressor:

    def decompress(
        self,
        compressed_file,
        output_file,
        reverse_codes
    ):

        with open(compressed_file, "r") as file:
            bit_string = file.read()

        current_code = ""
        decoded_text = ""

        for bit in bit_string:

            current_code += bit

            if current_code in reverse_codes:

                decoded_text += reverse_codes[current_code]
                current_code = ""

        with open(output_file, "w", encoding="utf-8") as file:
            file.write(decoded_text)

        return decoded_text