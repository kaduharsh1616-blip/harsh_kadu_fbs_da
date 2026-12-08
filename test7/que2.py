
a = input("Enter strings: ")

list = a.split(",")
uppercase_list = [i.upper() for i in list]

print("uppercase strings are:")
print(uppercase_list)