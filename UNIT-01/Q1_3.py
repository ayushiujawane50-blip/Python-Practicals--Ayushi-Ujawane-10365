
# Name:
# Roll No:
# Unit 1 - Q1.3

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")

    marks = []
    for j in range(4):
        marks.append(float(input("Enter subject marks: ")))

    students.append((roll, name, tuple(marks)))

students = tuple(students)

results = []

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((name, total, percentage, grade))
    print(name, total, percentage, grade)

print("\nTopper:", max(results, key=lambda x: x[2])[0])
print("Lowest:", min(results, key=lambda x: x[2])[0])

print("\nRanked Students:")
ranked = sorted(results, key=lambda x: x[2], reverse=True)

for r in ranked:
    print(r)

print("\nSubject Averages:")
for j in range(4):
    avg = sum(s[2][j] for s in students) / n
    print("Subject", j+1, ":", avg)

passed = sum(all(m >= 40 for m in s[2]) for s in students)
print("Students passing all subjects:", passed)
