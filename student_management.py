student = {
    "name": "Zach",
    "age": 25,
    "department": "Software Engineering",
    "country": "Nigeria"
}

print(student)
print("-----------------")

print(f"Student's name is: {student['name']}.")
print("-----------------")

print(f"Student's age is: {student.get('age')}.")
print("-----------------")

student["level"] = 300

student["age"] = 26

removed_place = student.pop("country")
print(f"Removed country: {removed_place}")
print("-----------------")

for key in student.keys():
    print(key)

print("-----------------")

for value in student.values():
    print(value)

print("-----------------")

for key, value in student.items():
    print(f"The key is {key} and the value is {value}.")