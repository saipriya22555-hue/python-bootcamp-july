num=int(input("enter the number:"))
a=0
b=1
if num==0:
    print("No terms")
elif num==1:
    print(a)
elif num>=2:
    print(a,end=" ")
    print(b,end=" ")
    for i in range (num-2):
        c=a+b
        a=b
        b=c
        print(c,end=" ")
else:
    print("Invalid input")



   
