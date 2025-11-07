#Find pairs of numbers in a list whose sum is equal to a given number.

user = input("Enter the numbers separated by spaces: ").split()
lst = [int(num) for num in user]

print(f"list: {lst}")

target_sum = int(input("Enter the target sum: "))
pairs = []

for i in range(len(lst) -1):
    for j in range(i+1, len(lst)):
        if lst[i] + lst[j] == target_sum:
            print(f"found pair: ({lst[i]}, {lst[j]}) at indices ({i}, {j})")
            pairs.append((lst[i], lst[j]))
            
#if no pairs found
if len(pairs) == 0:
    print(f"No pairs found with sum {target_sum}")
else:
    print(f"Pairs with sum {target_sum}: {pairs}")            