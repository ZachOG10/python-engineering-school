programming_languages = {"Python", "Java", "JavaScript", "Python", "C++"}

print(programming_languages)
print("---------------")

frameworks = set()

updated_languages = programming_languages.copy()

updated_languages.add("Go")
updated_languages.update(["Rust", "PHP"])
updated_languages.remove("Java")
updated_languages.discard("Ruby")

print(updated_languages)
print("---------------")

print("Python" in updated_languages)
print("Ruby" in updated_languages)
print("Java" not in updated_languages)