def search(arr, n, x):
    for i in range(0, n):
        if(arr[i] == x):
            return i
    return -1

arr =[2, 3, 4, 10, 13]
x = 50
n = len(arr)

result = search(arr, n, x)
if(result == -1):
    print("Element is not presented in array")
else:
    print("ELement in presented at index", result)
