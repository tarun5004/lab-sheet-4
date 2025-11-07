# Program to rotate a list by n positions to the left.

size = int(input("Enter the size of the list: "))
lst = []

for i in range(size):
    element = int(input(f"Enter the element {i+1}: "))
    lst.append(element)

n = int(input("Enter the number of positions to rotate the list: "))
n = n % size # To handle cases where n is greater than size

rotated_lst = []
for i in range(n, size):
    rotated_lst.append(lst[i])
for i in range(n):
    rotated_lst.append(lst[i])

print(f"original list: {lst}")
print(f"rotated list: {rotated_lst}")