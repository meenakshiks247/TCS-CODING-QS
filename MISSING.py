def missing(n,arr):
     l=len(arr)
     s1=(n+1)*(n+1+1)//2
     s2=sum(arr)
     return s1-s2

if __name__ == "__main__":
    n = int(input("Enter the number of elements: "))
    arr = list(map(int, input("Enter the elements separated by space: ").split()))
    missing_number = missing(n, arr)
    print(f"The missing number is: {missing_number}")



