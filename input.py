# Program to find the difference between '*' and '#'

# Take input from user
s=input("Enter the string (containing * and #): ")

star=0
hash_=0

# Count manually using loop
for ch in s:
    if ch=='*':
        star+= 1
    elif ch=='#':
        hash_+= 1

# Compute the result
result=star - hash_

# Print result
print("Value of S:", result)
