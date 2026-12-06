class InvalidAgeError(Exception):
    pass
try:
    age=int(input("Enter the age:"))
    if age<18:
        raise InvalidAgeError("Age must be 18 or above.")
    print("Eligible.")
   

except ValueError:
    print("invalid input")

except InvalidAgeError as e:
    print("Error:", e)
