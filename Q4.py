class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass
def Student(name , age , marks):
    if age < 15 or age > 30:
        raise InvalidAgeError("Age must between 15 to 30")
    elif marks < 0 or marks > 100:
        raise InvalidMarksError("marks must between 0 to 100")    
    else:
        print("Data Added Successfully")

try:
    name = input("Enter Name : ")
    age = int(input("Enter Age : "))
    marks = int(input("Enter Marks : "))
    Student(name , age , marks)
except InvalidAgeError as e:
    print(e)
except InvalidMarksError as e:
    print(e)  
finally:
    print("Thank You")
    