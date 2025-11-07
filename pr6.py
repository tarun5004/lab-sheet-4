#Split a list into two halves.

user = input("Enter the numbers separated by spaces: ").split()

lst = []
for element in user:
    lst.append(int(element))
    
length = len(lst) 
middle = length // 2

first_half = [] 
second_half = []

for i in range(middle):
    first_half.append(lst[i])
    
for i in range(middle, length):
    second_half.append(lst[i])

print(f"original list: {lst}")
print(f"first half: {first_half}")
print(f"second half: {second_half}")