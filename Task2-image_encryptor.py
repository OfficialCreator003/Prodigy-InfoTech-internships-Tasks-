"""
Task-02: Image Encryption Tool
Encrypts and decrypts images by XOR-ing each pixel's color values with a
numeric key. XOR is its own inverse, so applying the same operation with the
same key again restores the original image.
"""

from PIL import Image


def process_image(input_path: str, output_path: str, key: int):
    image = Image.open(input_path)
    image = image.convert("RGB")
    pixels = image.load()
    width, height = image.size

    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)

    image.save(output_path)
    print(f"Saved processed image to: {output_path}")


def main():
    print("=== Image Encryption / Decryption Tool ===")
    print("(Uses XOR, so running it twice with the same key restores the original)")
    input_path = input("Enter path to input image: ").strip()
    output_path = input("Enter path for output image: ").strip()
    key = int(input("Enter numeric key (0-255): ").strip())

    if not 0 <= key <= 255:
        print("Key must be between 0 and 255.")
        return

    process_image(input_path, output_path, key)


if __name__ == "__main__":
    main()
