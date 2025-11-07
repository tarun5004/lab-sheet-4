#Find common keys between two dictionaries

n1 = int(input("how many items in first dict? "))
dict1 = {}
for i in range(n1):
    key = input(f"Enter key for item {i+1}: ")
    value = input(f"Enter value for item {i+1}: ")
    dict1[key] = value

n2 = int(input("how many items in second dict? "))
dict2 = {}
for i in range(n2):
    key = input(f"Enter key for item {i+1}: ")
    value = input(f"Enter value for item {i+1}: ")
    dict2[key] = value

commom_keys = []
for k in dict1:
    if k in dict2:
        commom_keys.append(k)
        
print(f"Common keys: {commom_keys}")        