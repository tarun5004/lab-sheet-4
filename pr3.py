# Program to remove all negative numbers from a list.

my_lst = input("Enter the numbers separated by spaces: ")
my_lst = my_lst.split()

positive_lst = []
for element in my_lst:
    if int(element) >= 0:
        positive_lst.append(int(element))

print(f"original list: {my_lst}")
print(f"list after removing negative numbers: {positive_lst}")