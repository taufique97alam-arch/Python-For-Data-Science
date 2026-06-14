# Writing File

file = open("demo.txt", "w")

file.write("Hello Python\n")
file.write("Welcome to File Handling")

file.close()

print("File Written Successfully")

# Reading File

file = open("demo.txt", "r")

content = file.read()

print(content)

file.close()