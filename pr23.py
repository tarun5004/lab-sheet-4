#Convert two lists into a dictionary

n = int(input("how many items in lists? "))
keys = []
values = []

for i in range(n):
    key = input(f"Enter key for item{i+1}:")
    value = int(input(f"Enter value for item{i+1}:"))
    keys.append(key)
    values.append(value)

d = {}
if len(keys) == len(values):
    for i in range (len(keys)):
        d[keys[i]] = values[i]
        
       
       
    print("Dictionary:", d)
else:
    print("Lists are of unequal length.")