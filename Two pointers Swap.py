def reverse(n):
    arr,i,j=list(range(1,n+1)),0,n-1
    while i<j:
        arr[i],arr[j]=arr[j],arr[i]
        i+=1;j-=1
    return arr

print(reverse(9))
print(reverse(2))
n=int(input("Enter the size of list : "))
print("Reverse of the number", reverse(n))
