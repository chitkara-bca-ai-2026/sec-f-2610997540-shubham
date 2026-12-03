import numpy as np


def read_integer(prompt, minimum=None):
    """Read an integer and optionally enforce a minimum value."""
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number.")


def read_float(prompt):
    """Read a decimal number, repeating the prompt after invalid input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid decimal number.")


def main():
    print("=" * 58)
    print("              SCIENTIFIC DATA PROCESSING TOOL")
    print("=" * 58)

    count = read_integer("How many readings do you want to enter? ", 1)
    readings_list = []
    for index in range(count):
        readings_list.append(read_float(f"Enter reading {index + 1}: "))

    readings = np.array(readings_list, dtype=float)
    baseline = np.zeros(count)

    print("\n--- Array Details ---")
    print("Original Readings       :", readings)
    print("Dimensions (ndim)       :", readings.ndim)
    print("Shape                   :", readings.shape)
    print("Total Items (size)      :", readings.size)
    print("Data Type (dtype)       :", readings.dtype)
    print("Baseline (Zeros)        :", baseline)

    print("\n--- Adjust Readings ---")
    offset = read_float("Enter adjustment value to add (e.g., 2.5): ")
    factor = read_float("Enter multiplier value to scale (e.g., 1.5): ")
    adjusted_by_offset = readings + offset
    adjusted_by_factor = readings * factor

    print("\n--- Adjusted Arrays ---")
    print(f"After adding {offset}       :", adjusted_by_offset)
    print(f"After multiplying by {factor}:", adjusted_by_factor)
    print("=" * 58)


if __name__ == "__main__":
    main()
