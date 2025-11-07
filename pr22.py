#Create dictionary with numbers and squares
n = int(input("Enter range: "))
squares = {}

if n > 0:
    for i in range (1, n +1):
        squares[i] = i * i
        
    print(f"Dictionary of squares: {squares}")
else:
    print("Range should be a positive integer.")    
