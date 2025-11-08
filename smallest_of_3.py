a=int(input("enter the first no: "))
b=int(input("enter the sec no: "))
c=int(input("enter the third no: "))
if a<b and a<c:
    print( a ," is the smallest number "),
elif b<a and b<c:
    print(b , "is the smallest no"),
else:
    print(c , "is the smallest no")