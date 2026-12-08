import random
secret=random.randint(1,50)
guess=int(input("Enter the number:"))
if secret==guess:
    print("You won!")
else:
     print("Try again!")
     print("The number is :",secret)
