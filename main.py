def main():
    print("Power Calculator")

    while input("Calculate a power? (y/n): ").strip().lower() == "y":
        base = float(input("Number: "))
        exponent = int(input("Power: "))
        print(f"{base} ** {exponent} = {base ** exponent}\n")


if __name__ == "__main__":
    main()
