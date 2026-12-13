def minimum(a,size):
    temp=a[0]
    for i in range(1, size):
        temp=min(temp,a[i])
    return temp

def maximum(a,size):
    temp=a[0]
    for i in range(1, size):
        temp=max(temp,a[i])
    return temp

a=[52, 453, 16835, 16985634, 1, 18]
size=len(a)
print(minimum(a, size))
print(maximum(a, size))
print(size)
