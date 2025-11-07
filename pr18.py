#18. Remove a key

n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key , value = input(f"Enter key and value for item {i+1}: ").split()
    d[key] = int(value)
    
r_key = input("Enter the key to remove: ")
    
    
if r_key in d:
        del d[r_key]
        print(f"Updated dictionary: {d}")
else:
        print(f"Key '{r_key}' not found in the dictionary.")