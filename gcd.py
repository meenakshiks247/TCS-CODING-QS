#BRUTE 
def gcd_brute(a, b):
    gcd = 1
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            gcd = i
    return gcd

# Example usage:
num1 = 36
num2 = 60
print("GCD (Brute Force) of", num1, "and", num2, "is", gcd_brute(num1, num2))

#OPTIMIZED

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Example usage:
num1 = 36
num2 = 60
print("GCD or HCF of", num1, "and", num2, "is", gcd(num1, num2))
