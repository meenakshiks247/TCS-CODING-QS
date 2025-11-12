'''A symmetric pair means:
If (a, b) exists in the array, and (b, a) also exists'''


pairs = [(1, 2), (3, 4), (2, 1), (4, 3), (5, 6)]

seen = set()

print("Symmetric pairs are:")
for a, b in pairs:
    if (b, a) in seen:          # Check if reverse already seen
        print(f"({a}, {b}) and ({b}, {a})")
    else:
        seen.add((a, b))        # Store the pair
