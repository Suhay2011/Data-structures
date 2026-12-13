a=[30, 60, 90, 120, 150]
total=sum(a)
n=len(a)
mean=total/n
print("Mean is =", mean)

a.sort()
if n%2==0:
    median=(a[n//2-1]+a[n//2])/2
else:
    median=a[n//2]
print("Median is =",median)
