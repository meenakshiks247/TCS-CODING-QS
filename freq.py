arr = [2, 3, 2, 5, 3, 2, 4]

freq = {}  # empty dictionary

for num in arr:
    if num in freq:         # if element already exists
        freq[num] += 1
    else:
        freq[num] = 1       # first occurrence

# print results
for key, value in freq.items():
    print(f"{key} occurs {value} times")


'''OR '''arr = [2, 3, 2, 5, 3, 2, 4]

# To avoid repeating elements, use a set
for num in set(arr):
    print(f"{num} occurs {arr.count(num)} times")

