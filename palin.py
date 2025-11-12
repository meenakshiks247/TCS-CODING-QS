# Input range from user
A = int(input("Enter the starting number: "))
B = int(input("Enter the ending number: "))

print(f"Palindrome numbers between {A} and {B} are:")

for num in range(A, B + 1):
    # Convert number to string to check palindrome easily
    if str(num) == str(num)[::-1]:
        print(num, end=" ")
