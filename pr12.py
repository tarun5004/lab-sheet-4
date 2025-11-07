#Find the maximum and minimum marks from a dictionary.

n = int(input("student count? "))
students = {}
for i in range(n):
    name , mark = input(f"Enter name and mark for student {i+1}: ").split()
    students[name] = int(mark)
    
    
values = students.values()
  
if len(values) ==0:
    print("No students found.")
else:
    current_max = values[0]        
    current_min = values[0]
    for mark in values:
        if mark > current_max:
            current_max = mark
        if mark < current_min:
            current_min = mark
    print(f"Maximum mark is: {current_max}")
    print(f"Minimum mark is: {current_min}")
