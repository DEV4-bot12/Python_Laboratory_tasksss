p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time: "))

print("Compound Interest =", p * (1 + r/100) ** t - p)