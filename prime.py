for i in range(start, end + 1):
    isprime = True
    for j in range(2, int(i**0.5) + 1):
        if i % j == 0:
            isprime = False
            break
    if isprime and i > 1:
        print(i)
