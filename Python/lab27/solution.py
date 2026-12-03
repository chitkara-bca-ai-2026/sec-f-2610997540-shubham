import numpy as np


def read_integer(prompt, minimum=None):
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
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid numerical value.")


def main():
    print("=" * 54)
    print("               DATA ANALYSIS & VARIATION TOOL")
    print("=" * 54)

    count = read_integer("How many values do you want to analyze? ", 1)
    values_list = []
    for index in range(count):
        values_list.append(read_float(f"Enter value {index + 1}: "))

    data = np.array(values_list, dtype=float)
    total = np.sum(data)
    mean = np.mean(data)
    minimum = np.min(data)
    maximum = np.max(data)
    variance = np.var(data)
    standard_deviation = np.std(data)
    above_mean = data[data > mean]

    print("\n--- Dataset Summary ---")
    print("Values Entered      :", data)
    print("Total Count         :", data.size)
    print(f"Sum                 : {total:.2f}")
    print(f"Mean (Average)      : {mean:.2f}")
    print(f"Minimum             : {minimum:.2f}")
    print(f"Maximum             : {maximum:.2f}")

    print("\n--- Spread & Variation Measures ---")
    print(f"Variance (var)      : {variance:.2f}")
    print(f"Std Deviation (std) : {standard_deviation:.2f}")
    if standard_deviation < 10:
        print("Spread Insight      : Low variation (values stay close to the mean).")
    else:
        print("Spread Insight      : High variation (values are widely spread out).")

    print("\n--- Values Above Mean ---")
    print("Above-Mean Values   :", above_mean)
    print("Count Above Mean    :", above_mean.size)
    print("=" * 54)


if __name__ == "__main__":
    main()
