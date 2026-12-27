
arr = [6, 5, 4, 3, 2, 1]
arr_size = len(arr)
print("Original array:", arr)

temp = arr[0]
arr[0] = arr[5]
arr[5] = temp
print("After one swap:", arr)

def reverseArray(arr, arr_size):
    for i in range(arr_size // 2):
        j = arr_size - 1 - i
        temp = arr[i]
        arr[i] = arr[j]
        arr[j] = temp

        reverseArray(arr, arr_size)
        print("Reversed Array:", arr)

    def isPalindrome(arr, arr_size):
        for i in range(arr_size // 2):
            if arr[i] != arr[arr_size - 1 - i]:
                return False
    print("Is [1, 2, 3, 2, 1]a palindrome?", isPalindrome([1, 2, 3, 2, 1], 5))
    print("Is [1, 2, 3] a palindrome?", isPalindrome([1, 2, 3], 3))
    
