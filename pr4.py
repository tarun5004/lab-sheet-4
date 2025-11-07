# Program to find the product of all elements in a list.
lst = input("Enter the numbers separated by spaces: ").split()
plst = []

for element in lst:
    plst.append(int(element))
    
product = 1
for num in plst:
    product *= num
    
print(f"list: {plst}")  
print(f"product of all elements: {product}")  

