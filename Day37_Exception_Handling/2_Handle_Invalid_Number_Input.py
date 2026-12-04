try:
    num=int(input("Enter the number:"))
    
    result=num**2
    print(result)
except ValueError:
    print("Invalid input! Please enter a number.")
