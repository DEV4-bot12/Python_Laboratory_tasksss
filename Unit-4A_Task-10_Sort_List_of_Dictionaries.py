students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 95},
    {"name": "Amit", "marks": 75}
]

ascending = sorted(students, key=lambda x: x["marks"])
descending = sorted(students, key=lambda x: x["marks"], reverse=True)

print("Ascending Order:")
for s in ascending:
    print(s)

print("Descending Order:")
for s in descending:
    print(s)