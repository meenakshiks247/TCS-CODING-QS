#BRUTE

def lcm_brute(a, b):
    max_num = max(a, b)

    while True:
        if max_num % a == 0 and max_num % b == 0:
            return max_num
        max_num += 1

# Example usage:
num1 = 12
num2 = 18
print("LCM (Brute Force) of", num1, "and", num2, "is", lcm_brute(num1, num2))

#OPTIMIZED

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a * b) // gcd(a, b)

# Example usage:
num1 = 12
num2 = 18
print("LCM of", num1, "and", num2, "is", lcm(num1, num2))
