student = {
    "name": "Ravi",
    "age": 18,
    "branch": "CSE"
}

print("Keys:", student.keys())

print("Values:", student.values())

print("Items:", student.items())

print("Get name:", student.get("name"))

student.update({"age": 19})
print("After update:", student)

student.pop("branch")
print("After pop:", student)