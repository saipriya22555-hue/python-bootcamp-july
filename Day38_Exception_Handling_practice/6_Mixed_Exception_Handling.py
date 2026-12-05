class InvalidMarksError(Exception):
    pass

try:
    marks = int(input("Enter the mark:"))

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")

    assert marks >= 0, "Number must be positive."

    print("Marks accepted.")

except ValueError:
    print("Please enter a valid number.")

except InvalidMarksError as e:
    print("Error:", e)

except AssertionError as e:
    print("Error:", e)
