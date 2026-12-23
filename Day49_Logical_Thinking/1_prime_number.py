num = int(input("Enter a number: "))

if num > 1:
    i = 2
    divisor = 0

    while i < num:
        if num % i == 0:
            divisor += 1
        i += 1

    if divisor == 0:
        print("Prime Number")
    else:
        print("Not a Prime Number")
else:
    print("Not a Prime Number")
