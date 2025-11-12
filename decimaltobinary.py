# Decimal to Binary Conversion (manual logic)

decimal = int(input("Enter a decimal number: "))
binary = ""

if decimal == 0:
    binary = "0"
else:
    while decimal > 0:
        remainder = decimal % 2
        binary = str(remainder) + binary   # add remainder to front
        decimal //= 2

print("Binary equivalent:", binary)


# Example usage:
num = int(input("Enter a decimal number: "))
binary = decimal_to_binary(num)
print(f"Binary representation: {binary}")
