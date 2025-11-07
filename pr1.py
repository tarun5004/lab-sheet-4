# Program 1: Sum and Average of List Elements
str_input = input("Enter the numbers separated by spaces: ")
str_lst = str_input.split()

lst = []
for element in str_lst:
    lst.append(int(element))

totalsum = 0
count = 0 

for num in lst:
    totalsum += num
    count += 1
    
if count > 0:
    average = totalsum / count
    
    print(f"list: {lst}")
    print(f"sum: {totalsum}")
    print(f"average: {average}")
    
else:
    print("list is empty") 