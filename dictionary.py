employee = {
    "personal_info": {
        "name": "Zach",
        "age": 25,
        "country": "Nigeria"
    },
    "job_info": {
        "role": "Python Developer",
        "experience": "Beginner",
        "salary": 100000
    }
}
print(f"--------------")
print(f"The employee's name is: {employee['personal_info']['name']}")
print(f"--------------")
print(f"Employee's job role: {employee['job_info']['role']}")

employee["job_info"]["experience"] = "Intermediate"
employee["personal_info"]["email"] = "aondowasezachariahog@gmial.com"
employee["personal_info"].pop("country")
employee["skills"] = {
    "language": "Python",
    "framwork": "Flask",
}

for section, details in employee.items():
    print(f"-------------")
    print(section)
    for key, value in details.items():
        print(f"-------------")
        print(f"{key}: {value}")
