import os

# Print current working directory
print("Current working directory:", os.getcwd())

# Change to target directory
os.chdir('C:\Users\omkar\VSCODE 3RD YR\PYTHON\dir_ &module')
print("Directory changed to new dir")
print("Current working directory:", os.getcwd())

# all files and folders
print("Contents of current directory:", os.listdir('.'))

# Create a new directory if it doesn't exist
dir_path = "C:\Users\omkar\VSCODE 3RD YR\PYTHON\dir_ &module\new dir\dir1"  
if os.path.exists(dir_path):
    print("Directory already exists.")
else:
    os.makedirs(dir_path)
    print("Directory created.")

# Rename 
oldName = "dir1"
newName = "renamed"

if os.path.exists(newName):
    print("Directory already renamed to:", newName)
elif os.path.exists(oldName):
    os.rename(oldName, newName) 
    print("Directory renamed successfully!")
else:
    print("Directory you entered does not exist!")

#remove directory
import os

dir_path = "C:\Users\omkar\VSCODE 3RD YR\PYTHON\dir_ &module\folder2\empty"

if os.path.exists(dir_path):
    os.rmdir(dir_path)
    print("Empty directory deleted.")
else:
    print("Directory does not exist.")