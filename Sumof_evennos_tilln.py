i=0
n=int(input("Enter the value of n :" ))
sum=0
while i<= n:
    if i%2==0:
        sum=i+sum
    i=i+1
print(sum)