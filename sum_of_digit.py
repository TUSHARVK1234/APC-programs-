n=int(input("Enter the number : "))
abs(n)
sum=0
while n>0:
    digit = n % 10
    sum += digit
    n=n//10
print(sum)
