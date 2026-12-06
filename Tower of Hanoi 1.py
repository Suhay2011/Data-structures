def honoi(n):
    if n == 0:
        return 0
    return 2 * honoi(n - 1) + 1

print("Honoi (1) =", honoi(1))
print("Honoi (2) =", honoi(2))

n = int(input("Enter number of disks (try 3 or 4) :"))
guess = input("What is honoi(" + str(n) +")?")
print(" Honoi(" +str(n) + ") =", honoi(n), "Your guess: ", guess)