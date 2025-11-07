#Flatten a nested list

from ast import literal_eval

input_str = input("Enter a nested list (e.g., [1, [2, 3], [4, [5]]]): ")
nested_list = literal_eval(input_str)

result = []
stack = []

for i in range(len(nested_list)-1, -1, -1):
    stack.append(nested_list[i])
    
while len(stack) > 0:
    item = stack.pop()
    if type(item) == list:
        #if isinstance(item, list):
        
        #push elements of the list to stack in reverse order
        for j in range(len(item)-1, -1, -1):
            stack.append(item[j])
    else:
        result.append(item)

print(f"Flattened list: {result}")