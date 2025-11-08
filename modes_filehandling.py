# Read mode only
file = open("modefile.txt", "r")
contents = file.read()
print("Read only:", contents)
file.close()

# Write mode only
file = open("modefile.txt", "w")
file.write("It's the new content")
file.close()
file = open("modefile.txt", "r")
print("Write only:", file.read())
file.close()

# Append mode only
file = open("modefile.txt", "a")
file.write("\nIt's the appended content")
file.close()
file = open("modefile.txt", "r")
print("Appended contents:\n", file.read())
file.close()

# Delete file contents
file = open("modefile.txt", "r+")
file.truncate(0)
print("Contents deleted\n")
file.close()

# Read + Write mode
file = open("modefile.txt", "r+")
file.write("Read & write mode")
file.seek(0)
contentsr = file.read()
print("Read + Write contents:\n", contentsr)
file.close()

#write + read mode
file = open("filehandling.txt", "w+")
file.write("Written using w+ mode.\n")
file.seek(0) 
content = file.read()
print("Read after writing:\n", content)
file.close()

#append+read mode
file = open("filehandling.txt", "a+")
file.seek(0)
content = file.read()
print("Before appending:\n", content)
file.write("\nAppended using a+ mode.")
file.close()

