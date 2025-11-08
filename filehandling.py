# using with function
with open("filehandling.txt", "a") as file:
    file.write("What are you doing?\n")

with open("filehandling.txt", "r") as file:
    content = file.read()
    print("File contents after first append:\n", content)

# using open function
file = open("filehandling.txt", "a+")

file.seek(0)  
content = file.read()
print("File contents before appending anything:\n", content)

file.write("\nNew appended content\n")

file.close()