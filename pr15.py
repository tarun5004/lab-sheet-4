#Sort a dictionary by keys.

n = int(input("how many items in dictionary? "))
d = {}
for i in range(n):
    key, value = input(f"Enter key and value for item {i+1}: ").split()
    d[key] = int(value)

# Sort by keys and print list of (key, value)
sorted_items = sorted(d.items(), key = lambda kv: kv[0])  # sorts by key
print("Sorted by keys:", sorted_items)