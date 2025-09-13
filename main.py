rows = int(input("Please Enter The Total Number of row: "))
number = 1

print("Floyd's Triangle")

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print (number , end = ' ')
        
    print()