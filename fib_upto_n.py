#fib series upto n no
n=int(input("Enter the value of n: "))
first,sec=0,1
while first<=n:
    print(first,end=' ')

    temp= first + sec
    first=sec
    sec=temp
