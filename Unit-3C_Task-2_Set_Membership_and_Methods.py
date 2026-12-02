my_set = {10, 20, 30, 40}

print("Original Set:", my_set)

print("Is 20 present?", 20 in my_set)

my_set.add(50)
print("After Add:", my_set)

my_set.remove(10)
print("After Remove:", my_set)

my_set.discard(30)
print("After Discard:", my_set)