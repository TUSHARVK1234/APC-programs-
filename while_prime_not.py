n=int(input("Enter the numver to check: "))
i=2
while i<n:
    if n % i == 0:
        print("It can be divided by", i,"so not prime")
        break
    i=i+1
else:
    print("the no isn't divided by any no between 2 and ",n-1,"so its a prime no ") 
    