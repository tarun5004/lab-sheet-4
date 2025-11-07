# 11: Create and display student dictionary

n_students = int(input("students count: "))
students = {}
for i in range(n_students):
    name , mark = input(f'enter name and mark for student {i+1} (example: Alice 85): ').split()
    students[name] = int(mark)
    
    print(f"Students dict: {students}")
print("List of students and marks:")
for name, mark in students.items():
    print(f"name -> {name}, mark -> {mark}")