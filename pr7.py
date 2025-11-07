#Check if a list is sorted or not.

user_input = input("Enter the numbers separated by spaces: ").split()

num_lst = [int(num) for num in user_input]

print(f"list: {num_lst}")

if len(num_lst) <= 1:
    print("The list is sorted.")
else:
    is_sorted = True
    
    for i in range(len(num_lst)-1):
        a = num_lst[i]
        b = num_lst[i+1]
        
        print(f"checking index {i} and {i+1}: {a} <= {b}")
        
        if a > b:
            print(f"Found {a} > {b}. Hence, the list is not sorted.")
            is_sorted = False
            break
        else:
            print(f"{a} <= {b}. continuing...")
            
if is_sorted:
    print("The list is sorted.")
                