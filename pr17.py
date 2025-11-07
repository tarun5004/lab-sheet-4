#17. Update the value of a key
n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key , value = input(f"Enter key and value for item {i+1}: ").split()
    d[key] = int(value)
    
key_to_update = input("Enter the key to update: ")

if key_to_update in d:
    new_value = int(input(f"Enter new value for key '{key_to_update}': "))
    d[key_to_update] = new_value
    print(f"Updated dictionary: {d}")
else:
    print(f"Key '{key_to_update}' not found in the dictionary.")