#"Sort dictionary by values

n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key , value = input(f"Enter key and value for item {i+1}: ").split()
    d[key] = int(value)
    
keys = list(d.keys())
for i in range(len(keys)):
    for j in range(i+1, len(keys)):
        if d[keys[i]] > d[keys[j]]:
            temp = keys[i]
            keys[i] = keys[j]
            keys[j] = temp
            
            sorted_dict = {}
            for k in keys:
                sorted_dict[k] = d[k]
            
            
            print("Sorted by values:", sorted_dict)
        else:
            print("No items found.")