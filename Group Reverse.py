def group(n):
    arr=[15,4324,965498, 24543,998733,223]
    for i in range(0,6,n):
        arr[i:i+n]=arr[i:i+n][:: -1]
    return arr

print(group(2))
print(group(5))

n=int(input("Enter the group size :"))

print("This is hroup reverse", group(n))
