#Create a list of squares of numbers from 1 to n.
n = int(input("Enter a positive integer n: "))
squares = []

for i in range (1, n + 1):
    squares.append(i**2)
    
print(f"List of squares from 1 to {n}: {squares}")    