# write a program to take user input and to addition multiplication and subtraction
num1 = int(input("Enter the numer:"))
num2=int(input("Enter the number:"))
num3 =int(input("Enter the number:"))
if(num1 < 0 or num2 < 0 or num3 < 0):
    print("NO opertaions can be performed on negative numbers")
else:
    display = input("Enter the operation you want to perform(add,sub,mult):")
    add= int(num1)+int(num2)+int(num3)
    sub=int(num1)-int(num2)-int(num3)
    mult=int(num1)*int(num2)*int(num3)
    if display =="add":
        print("result after addition :",add)
    elif display =="sub":
        print("result after subtraction :",sub)
    elif display =="mult":
        print("result after multiplication :",mult)
    else:
        print("Invalid operation")