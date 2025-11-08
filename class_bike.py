# print("-------class bike without constructor--------")
# class Bike:
#     name=""
#     power=0
# bike1=Bike()
# bike1.name="ZX10R"
# bike1.power=1000
# print(f"we have object as {bike1} and its details are as follows : \n BIKE NAME/MODEL : {bike1.name} \n BIKE ENGINE SPECS:{bike1.power}cc ")
# print(type(bike1.power))
# print("\n")

# print("-------class bike by using constructor--------")
# class Bike:
#     def __init__(self,name,engine):
#         self.name=name
#         self.engine=engine
# bike2=Bike("S1000R",1000)
# print(f"we have object as {bike2} and its details are as follows : \n BIKE NAME/MODEL : {bike2.name} \n BIKE ENGINE SPECS:{bike2.engine}cc ")
# print("\n")

print("-------class bike by using constructor and function--------")
class Biker:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_info(self):
        print(f"we have object as {Biker} and its details are as follows : \n BIKER NAME : {self.name} \n BIKER age : {self.age} years")
Biker1=Biker("Omkar",21)
Biker1.display_info()
