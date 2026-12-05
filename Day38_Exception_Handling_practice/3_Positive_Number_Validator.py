try:
    number = int(input("Enter the number:"))

    if number <= 0:
        raise ValueError("Number must be positive.")

    print("Valid positive number.")

except ValueError as e:
    print("Error:", e)
