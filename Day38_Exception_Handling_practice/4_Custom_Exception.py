class InvalidMarkError(Exception):
    pass

try:
    marks = int(input("Enter your mark:"))

    if marks < 0 or marks > 100:
        raise InvalidMarkError(" Marks must be between 0 and 100.")

    print("Valid marks.")

except InvalidMarkError as e:
    print("Error:", e)
