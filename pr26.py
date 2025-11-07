#Check if two dictionaries are equal

n1 = int(input("how many items in first dict? "))
dict1 = {}
for i in range(n1):
    key , value = input(f"enter key and value for item {i+1}: ").split()
    dict1[key]= int(value)

n2 = int(input("how many items in second dict? "))
dict2 = {}
for i in range(n2):
    key , value = input(f"enter key and value for item {i+1}: ").split()
    dict2[key]= int(value)

equal = True
if len(dict1) == len(dict2):
    for k in dict1.keys():
        if k in dict2 or dict1[k] != dict2[k]:
            equal = False
            break
        
else:
    equal = False
    
if equal:
    print("Dictionaries are equal.")
else:
    print("Dictionaries are not equal.")
            