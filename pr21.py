#Find the key with maximum value
n = int(input("how many items in dictionary? "))
d = {}

if n > 0:
    for i in range(n):
        key, value = input(f"Enter key and value for item {i+1}: ").split()
        d[key] = int(value)
    
    keys = list(d.keys())
    max_key = keys[0]
    
    for k in keys:
        if d[k] > d[max_key]:
            max_key = k
            
            
    print(f"Key with maximum value: {max_key} (Value: {d[max_key]})")
else:
    print("Dictionary is empty.")           

