arr = [2, 3, -2, 4]
n = len(arr)
max_product = arr[0]

for i in range(n):
    product = 1
    for j in range(i, n):
        product *= arr[j]
        if product > max_product:
            max_product = product

print("Maximum product subarray:", max_product)
