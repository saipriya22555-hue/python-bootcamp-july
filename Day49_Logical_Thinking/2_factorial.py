num=int(input("Enter the number:"))
if num>=0:
    fact=1
    for i in range(1,num+1):
        fact=fact*i
    print("Factorial of",num,":",fact)
else:
    print("Factorial is not defined for negative numbers")
