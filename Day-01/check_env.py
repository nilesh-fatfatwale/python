# 1] check the user input enviroment
env=input("enter the enviroment: ")

print("The user input environment is :",env)

# 2] Conditional statement
if env == "prod":
    print("Dont deploy on friday")
elif env == "stg":
    print("Take Backup")
else:
    print("Safe to deploy on anyday")



# 2] type casting

a= int(input("Enter the value first for calculation :"))
b= int(input("Enter the value secound for calculation :"))

print("The Addition of value a and b is :",a+b)
print("The Substraction of value a and b is :",a-b)
print("The Division of value a and b is :",a/b)
print("The Multiplication of value a and b is :",a*b)




