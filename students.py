
num_students = int(input("How many students? "))

while num_students < 3 or num_students > 10:
    print("Please enter a number between 3 and 10.")
    num_students = int(input("How many students? "))

students = []
scores = []


for i in range(num_students):
    name = input(f"Student {i+1} name: ")
    score = int(input(f"{name}'s score (0-100): "))

    while score < 0 or score > 100:
        print("Score must be between 0 and 100.")
        score = int(input(f"{name}'s score (0-100): "))

    students.append(name)
    scores.append(score)


print("\nResults:")
for i in range(num_students):
    score = scores[i]

    
    if score >= 85:
        grade = "HD"
    elif score >= 75:
        grade = "D"
    elif score >= 65:
        grade = "C"
    elif score >= 50:
        grade = "P"
    else:
        grade = "F"

    print(f"{students[i]}: {score} ({grade})")

# Class average
average = sum(scores) / num_students
print(f"\nAverage score: {average:.2f}")

# Highest and lowest
highest_score = max(scores)
lowest_score = min(scores)

highest_name = students[scores.index(highest_score)]
lowest_name = students[scores.index(lowest_score)]

print(f"Highest: {highest_name} ({highest_score})")
print(f"Lowest: {lowest_name} ({lowest_score})")
