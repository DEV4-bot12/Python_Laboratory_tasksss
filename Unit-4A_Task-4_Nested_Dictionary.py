students = {
    1: {"name": "Ravi", "marks": 85},
    2: {"name": "Rahul", "marks": 90},
    3: {"name": "Priya", "marks": 95}
}

for student in students.values():
    print("Name:", student["name"])
    print("Marks:", student["marks"])