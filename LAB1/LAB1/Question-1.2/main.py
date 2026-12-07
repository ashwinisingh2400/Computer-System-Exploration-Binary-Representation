choice = input("Enter 'd' for decimal or 'b' for binary: ").strip().lower()

if choice == 'd':
    try:
        n = int(input("Enter a non-negative decimal number: "))

        if n < 0:
            print("Invalid input! Enter a non-negative number.")
        else:
            binary = format(n, 'b')
            print("Binary equivalent:", binary)

    except ValueError:
        print("Invalid input! Please enter an integer.")

elif choice == 'b':
    binary = input("Enter a binary number: ").strip()

    if len(binary) > 0 and all(ch in '01' for ch in binary):
        decimal = int(binary, 2)
        print("Decimal equivalent:", decimal)
    else:
        print("Invalid binary input! Use only 0 and 1.")

else:
    print("Invalid choice! Enter d or b.")
