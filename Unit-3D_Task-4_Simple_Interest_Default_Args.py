def simple_interest(p, t, r=5):
    si = (p * t * r) / 100
    return si

p = 1000
t = 2

print("Interest with default rate:", simple_interest(p, t))
print("Interest with explicit rate:", simple_interest(p, t, 10))