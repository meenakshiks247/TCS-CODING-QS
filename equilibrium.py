'''An equilibrium index in an array is a position i where:


Sum of elements on the left of i=Sum of elements on the right of i'''


arr = [1, 3, 5, 2, 2]
n = len(arr)

for i in range(n):
    left_sum = sum(arr[:i])     # sum of elements before i
    right_sum = sum(arr[i+1:])  # sum of elements after i
    
    if left_sum == right_sum:
        print("Equilibrium index is:", i)
        break
else:
    print("No equilibrium index found.")
