#Convert a list into a string without using join().

input_str = input("Enter the numbers separated by spaces: ").split()
num = [int(n) for n in input_str]

print(f"list: {num}")

result = ""
for i in range(len(num)):
    result += str(num[i])

print(f"String: {result}")