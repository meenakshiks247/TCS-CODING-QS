'''A year is a leap year if:

It is divisible by 4

But not divisible by 100, unless it is also divisible by 400
'''



def is_leap_year(year):
    if (year % 4 == 0):
        if (year % 100 == 0):
            if (year % 400 == 0):
                return True
            else:
                return False
        else:
            return True
    else:
        return False

# Example usage:
year = 2024
if is_leap_year(year):
    print(year, "is a Leap Year")
else:
    print(year, "is NOT a Leap Year")
