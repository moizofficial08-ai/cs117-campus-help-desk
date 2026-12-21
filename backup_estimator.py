from math import isfinite


def positive(prompt, number_type=float):
    while True:
        try:
            value = number_type(input(prompt))
            if value > 0 and isfinite(value):
                return value
        except (ValueError, OverflowError):
            pass
        print("Enter a positive number.")


def main():
    count = positive("Number of files: ", int)
    total = 0.0
    for index in range(1, count + 1):
        total += positive(f"File {index} size (MB): ")
    capacity = positive("Available storage (GB): ") * 1024
    speed = positive("Backup speed (Mbps): ")
    copies = positive("Number of backup copies: ", int)
    required = total * copies
    print(f"Source files: {total:.2f} MB")
    print(f"Space for {copies} copies: {required:.2f} MB")
    print(f"Estimated serial time: {required * 8 / speed:.2f} seconds")
    if required <= capacity:
        print("All copies fit.")
    else:
        print("The requested copies do not fit.")


if __name__ == "__main__":
    main()
