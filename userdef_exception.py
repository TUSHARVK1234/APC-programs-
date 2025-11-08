class MyCustomException(Exception):
    pass
def check_age(age):
    if age< 18 :
        raise MyCustomException ("Your age is below, 18 cant access")
    else:
        print("acccess granted ")
age=int(input("enter your age : "))
try:
    check_age(age)
except MyCustomException as e :
    print("caught an error ",e )