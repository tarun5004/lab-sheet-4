#Check if a key exists in a dictionary
n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key , value = input(f"Enter key and value for item {i+1}: ").split()
    d[key] = int(value)
    
check_key = input("Enter the key to check: ")
found = False

for k in d.keys():
    if k == check_key:
        found = True
        break
    
    
    if found:
        print(f"Key '{check_key}' exists in the dictionary.")    
    else:
        print(f"Key '{check_key}' does not exist in the dictionary.")