#Create a nested dictionary for student detail

n = int(input("Enter number of students: "))
students = {}

if n > 0:
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        age = int(input(f"Enter age of student {i+1}: "))
        marks = int(input(f"Enter marks of student {i+1}: "))
        students[name] = {"age": age, "marks": marks}
        
    print(f"Students dictionary: {students}")
else:
    print("Number of students should be a positive integer.")
       