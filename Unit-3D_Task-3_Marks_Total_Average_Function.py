def calculate(a, b, c):
    total = a + b + c
    average = total / 3
    return total, average

m1 = int(input("Enter marks of subject 1: "))
m2 = int(input("Enter marks of subject 2: "))
m3 = int(input("Enter marks of subject 3: "))

total, average = calculate(m1, m2, m3)

print("Total Marks:", total)
print("Average Marks:", average)