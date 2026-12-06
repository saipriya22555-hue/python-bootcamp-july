class InvalidMarksError(Exception):
    pass
try:
    marks=int(input("Enter the marks:"))
    if 0>marks or marks>100:
        raise InvalidMarksError(""Marks must be between 0 and 100."")
    print("Marks accepted.")
   

except ValueError:
    print("invalid input")

except InvalidMarksError as e:
    print("Error:", e)
