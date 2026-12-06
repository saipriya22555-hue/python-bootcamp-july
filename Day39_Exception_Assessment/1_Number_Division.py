try:
    a=int(input("Enter the number1:"))
    b=int(input("Enter the number2:"))
    result=a/b
    print("Result:",result)

except ValueError:
    print("invalid input")
except ZeroDivisionError:
    print("cann't divide by zero")
finally:
    print("Calculation completed.")
