a=["India", "California", "UK", "USA", "India"]
target=input("Enter whick place you are looking for")

count=0
for i in range(0, len(a)):
    if a[i]==target:
        count+=1
        print("It is found at index",i)
print("Number of times ", target,"COmes is", count)
