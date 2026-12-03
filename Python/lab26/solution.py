import numpy as np


def read_index(prompt, limit):
    """Read an integer index that is inside the grid."""
    while True:
        try:
            value = int(input(prompt))
            if 0 <= value < limit:
                return value
            print(f"Index must be from 0 to {limit - 1}.")
        except ValueError:
            print("Please enter a whole number.")


def read_integer(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def main():
    pixels = np.arange(10, 161, 10).reshape(4, 4)

    print("=" * 48)
    print("             IMAGE DATA PROCESSING TOOL")
    print("=" * 48)
    print("\n--- 1. Original 4x4 Pixel Grid ---")
    print(pixels)
    print("Shape      :", pixels.shape)
    print("Dimensions :", pixels.ndim)

    print("\n--- 2. Pixel Indexing ---")
    print("Top-left pixel [0, 0] :", pixels[0, 0])
    print("Bottom-right [-1, -1] :", pixels[-1, -1])
    row = read_index("Enter row index (0-3) to inspect: ", 4)
    column = read_index("Enter column index (0-3) to inspect: ", 4)
    print(f"Pixel at ({row}, {column}) = {pixels[row, column]}")

    print("\n--- 3. Slicing & Cropping ---")
    column_index = read_index("Enter column index (0-3) to extract full column: ", 4)
    print(f"Column {column_index} pixels:", pixels[:, column_index])

    cropped_region = pixels[:2, :2].copy()
    print("\nCropped Top-Left 2x2 Region:")
    print(cropped_region)
    brightness = read_integer("Enter brightness value to add to cropped patch: ")
    brightened_crop = np.clip(cropped_region + brightness, 0, 255)
    print("Brightened Crop:")
    print(brightened_crop)
    print("Original Image Top-Left [0, 0] Still Unchanged:", pixels[0, 0])

    print("\n--- 4. Reshaping & Orientation ---")
    reshaped = pixels.reshape(2, 8)
    print("Reshaped (2x8):")
    print(reshaped)
    print("Transposed (.T):")
    print(pixels.T)
    flattened = pixels.flatten()
    print("Flattened Back to 1D:", flattened)
    print("Flattened Shape       :", flattened.shape)
    print("=" * 48)


if __name__ == "__main__":
    main()
