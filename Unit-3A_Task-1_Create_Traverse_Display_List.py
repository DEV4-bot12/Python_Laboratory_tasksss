my_list = []

n = int(input("Enter number of elements: "))

for i in range(n):
    x = input("Enter element: ")
    my_list.append(x)

print("List elements are:")

for item in my_list:
    print(item)