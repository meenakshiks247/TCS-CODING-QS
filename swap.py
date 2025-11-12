
def swap(arr,k):  
    n=len(arr) 
    t=arr[k-1]
    arr[k-1]=arr[n-k]
    arr[n-k]=t 
   
    print(arr) 

a = list(map(int, input("Enter list elements separated by space: ").split()))


kl=int(input())
swap(a,kl)   