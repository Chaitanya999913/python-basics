num1 = float(input("Enter a first number: "))
num2 = float(input("Enter a second number: "))
print("Choose operation * - + / ")

choice = input("Enter your choice: ")

if choice =="+":
    result = num1+num2

elif choice =="-":
    result = num1-num2

elif choice =="*":
    result = num1*num2

elif choice =="/":
    if num2 ==0:
        result="Error ! num is zero"

    else:
        result=num1/num2

else:
    result="invalid operation: "

print("result: ",result)
