personal_info = {
    "name": "Zach",
    "age": 25,
    "country": "Nigeria"
}

professional_info = {
    "language": "Python",
    "experience": "Beginner",
    "country": "Ghana"
}

education = {
    "institution": "University",
    "qualification": "Bachelor's Degree"
}

developer = personal_info.copy()
developer.update(professional_info)
print(developer)
print(f"-------------")
print(personal_info)
print(f"-------------")

complete_profile = {
    **personal_info,
    **professional_info,
    **education,
}
print(complete_profile)
print(f"--------------")

combined_info = personal_info | professional_info
print(combined_info)