num=input("Enter the number:")

try:
    number=int(num)
    result=number*2

except ValueError:
    print("Please enter a valid number.")

else:
    print("Result:", result)
    
finally:
    print("Program completed.")
