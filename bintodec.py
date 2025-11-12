

binary = input("Enter a binary number: ")
decimal = 0

for i in range(len(binary)):
    bit = binary[i]
    power = len(binary) - i - 1   # position from right
    decimal += int(bit) * (2 ** power)

print("Decimal equivalent:", decimal)
