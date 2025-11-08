# # print("\"omkar\" is a good boy\n and \'anu\' is a good girl haha",7,8,9,sep="~",end="001")
# # a=1
# # print(a)
# # a1=5
# # print(a1)
# # print(a+a1)
# # print("The type of datatype of a is: " , type(a))
# # print("The type of datatype of a1 is: " , type(a1))
# # b="omkar"
# # c=3.14
# # print("The type of datatype of b is: " , type(b))
# # print("The type of datatype of c is: " , type(c))
# # list1=[1,2,3,4,"omkar","abhi","ganesh","ap",["o","m"],[1,2,3]]
# # print(list1)
# # tuple1=(1,2,3,"o","m")
# # print(tuple1)
# # bool=True
# # dict1={"name":"omkar","age":20,"can vote":bool}
# # print(dict1)


# print("CALCULATOR BY OMKAR \n")
# a=float(input("Enter the value of a:  "))
# b=float(input("entre the value of b:  "))
# oper=input("Enter the operator from following +,-,/,//,%,*,**:  ")
# if oper == "+":
#     result = a+b
# elif oper == "-":
#     result = a-b
# elif oper=="*":
#     result=a*b 
# elif oper=="**":
#     result=a**b
# elif oper=="/":
#     result=a/b
# elif oper=="//":
#     result=a//b
# elif oper=="%":
#     result=a%b
# else:
#     print("invaild operator")
# print("result of the operation " , oper ,f"is: {result} " )

print("CCALCULATOR USING CASE")
a=int(input("enter the value of a : "))
b=int(input("enter the value of b: "))
oper=input("choose the operator from the following +,-,/,//,%,*,**: ")
match oper:
    case '+':
        print( f"result: {a+b}")
    case '-':
       print( f"result: {a-b}")
    case '*':
        print( f"result: {a*b}")
    case '**':
        print( f"result: {a**b}")
    case '/':
        print( f"result: {a/b}")
    case '//':
        print( f"result: {a//b}")
    case '%':
        print( f"result: {a%b}")
    case _:
        print( "Warning !! Enter a valid operator!!")






