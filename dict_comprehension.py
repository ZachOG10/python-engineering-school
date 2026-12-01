numbers = [2, 4, 6, 8, 10]

new_numbers = {number: number ** 3 for number in numbers}
print(new_numbers)
print(f"-----------------")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

odd_numbers = {
    number : number ** 2
    for number in numbers
    if number % 2 != 0   
}
print(odd_numbers)
print(f"----------------")

scores = {
    "Zach": 75,
    "John": 45,
    "Mary": 90,
    "David": 60
}

updated_scores = {
    student : score + 5
    for student, score in scores.items()
    if score >= 60

}
print(updated_scores) 