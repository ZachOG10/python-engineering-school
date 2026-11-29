developer = {
    "name": "Zach",
    "language": "Python",
    "experience": "Beginner"
}

developer.update({
    "experience": "intermediate",
    "country": "Nigeria"
})

developer.setdefault("framework", "flask")
fig = developer.popitem()
print(fig)

new_developer = developer.copy()
new_developer["language"] = "Java"
print(developer)
print(new_developer)
