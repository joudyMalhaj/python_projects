
print ("\33[31m Welcome to the simple calculator!\n")
print ("\33[32m Please select an operation:")
print ("1. Addition :+")
print ("2. Subtraction :-")
print ("3. Multiplication :*")
print ("4. Division : /")

operation = input("\33[34mEnter the number corresponding to the operation you want to perform: ")

if operation in ['1', '2', '3', '4']:
    num1 = float(input("\33[30mEnter the first number: "))
    num2 = float(input("\n \33[30mEnter the second number: "))

    if operation == '1':
       print("\n\33[36m the result is:"+str(num1 + num2))
    elif operation == '2':
         print("\n\33[36m the result is:"+str(num1 - num2))
    elif operation == '3':
            print("\n \33[36mthe result is:"+str(num1 * num2))
    elif operation == '4':
        if num2 != 0:
            print("\n \33[36m the result is:"+str(num1 / num2))
        else:
            print("\n\31[33mError: Division by zero is not allowed.")
else:
    print("\n\35[40mInvalid input. Please select a valid operation.")

print("\n\33[38mThank you for using the simple calculator!") 
print ("\n\33[0m Goodbye!")