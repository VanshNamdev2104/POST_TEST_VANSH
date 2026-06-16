import json

students_data = [
    {
        "name": "Vansh",
        "age": 20,
        "city": "Bhopal",
        "course": "B.Tech",
        "marks": 85
    },
    {
        "name": "Rohit",
        "age": 21,
        "city": "Indore",
        "course": "B.Tech",
        "marks": 62
    },
    {
        "name": "Abhay",
        "age": 19,
        "city": "Delhi",
        "course": "BCA",
        "marks": 78
    },
    {
        "name": "Yug",
        "age": 22,
        "city": "Mumbai",
        "course": "MCA",
        "marks": 92
    }
]

with open('students.json', 'w') as file:
    json.dump(students_data, file, indent=4)
with open('students.json', 'r') as file:
    loaded_students = json.load(file)
print("Students with marks > 70:")
for student in loaded_students:
    if student['marks'] > 70:
        print(student)
total_students = len(loaded_students)
print("Total number of students:", total_students)

