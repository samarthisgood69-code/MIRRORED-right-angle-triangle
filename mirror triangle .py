rows = int(input("Enter the number of rows: "))

for i in range(1, rows + 1):
    # Loop to print leading spaces
    for j in range(rows - i):
        print(" ", end="")
    
    # Loop to print stars
    for k in range(i):
        print("*", end="")
        
    # Move to the next line
    print()
