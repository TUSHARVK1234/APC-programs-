#factorial upto n numbers 
n=int(input("enter the value of n: "))
fact,i=1,1
while i<n:
    fact=fact*i
    i=i+1
print("the factorial of", n , "is: " , fact )