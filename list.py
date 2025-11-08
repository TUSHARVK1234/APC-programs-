l1=[]
l1=input("enter the elements to input in string: ").split()
print("Current list is : ", l1,"\n")

# OPERATIONS && FUNCTIONS on list 

print("OPERATIONS && FUNCTIONS on list \n")
print("first element in list: ",l1[1])
print("last element in list: ",l1[-1])
print("number of elements in list: ",len(l1))
print("reversed list: ",l1[::-1])
print("appending new elemtnt in the list: ",l1.append(5))
print("popinging element from list: ",l1.pop(-1))
l2=[1,2,"A","B"]
print("the final list is : ",l1+l2)
l3=[3,4,4,6,5,3,1,5,0,0]
l3.sort()
print("sorted list l3 is: ", l3)

