ctry:
    number = int(input("Enter your number:"))

    assert number > 0, "Number must be positive."

    print("Positive number.")

except ValueError:
    print("Please enter a valid number.")

except AssertionError as e:
    print("Error:", e)
