try:
    num1=int(input("Enter the number:"))
    num2=int(input("Enter the number:"))
    result=num1/num2
    print(result)
except ZeroDivisionError:
    print("cannot divide by zero")
