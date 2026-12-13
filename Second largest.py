def secondLargest(a,size):
    largest=SL=-19929312233
    for i in range(size):
        if(a[i]>largest):

            SL=largest
            largest=a[i]

        elif(a[i]> SL and a[i] != largest):
            SL = a[i]

    print(SL)

a=[1,3,5,7,9,11,13]
size=len(a)
secondLargest(a,size)
