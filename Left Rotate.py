def left(n):
    arr=[1,2,3,4,5,6,7,8,9,10]
    n=n%len(arr)
    return arr[n:] + arr [:n]

print(left(3))
print(left(8))

n=int(input("Enter the no of rotation"))

print("Left rotate is done =", left(n))
