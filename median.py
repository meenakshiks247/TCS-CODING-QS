arr = [7, 2, 5, 3, 9, 1]
arr.sort()   # Step 1: Sort the array

n = len(arr)

# Step 2: Check if n is odd or even
if n % 2 == 0:
    median = (arr[n//2 - 1] + arr[n//2]) / 2
else:
    median = arr[n//2]

print("Sorted Array:", arr)
print("Median:", median)
