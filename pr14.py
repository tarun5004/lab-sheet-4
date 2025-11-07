#merge two dictionaries

dict1 = int(input("how much items in first dict? "))
d1 = {}
for i in range(dict1):
    key, value = input(f"Enter key and value for item {i+1}: ").split()
    d1[key] = int(value)

dict2 = int(input("how much items in second dict? "))
d2 = {}
for i in range(dict2):
    key, value = input(f"Enter key and value for item {i+1}: ").split()
    d2[key] = int(value)

merged_dict = {**d1, **d2}
print(f"Merged dictionary: {merged_dict}")
# If there are duplicate keys, values from the second dictionary will overwrite those from the first.