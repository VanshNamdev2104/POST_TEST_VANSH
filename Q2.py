class Person:
    def walk(self):
        print("Person is walking")
    def talk(self):
        print("person is talking")
class Teacher(Person):
    def teach(self):
        print("teacher is teaching")

class student(Person):
    def study(self):
        print("student is studying")
t = Teacher()
t.walk()
t.talk()
t.teach()
s = student()
s.walk()
s.talk()
s.study()
    