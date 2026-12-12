rowSize = int(input("Enter the number of rows:"))
if rowSize%2==0:
    DiamondRow = int(rowSize/2)
else:
    DiamondRow = int(rowSize/2)+1 
space = DiamondRow - 1
for i in range(1, DiamondRow + 1):
    for j in range(1, space+1):
        print(end ="  ")
    space = space - 1
    num = 1
    for j in range(2*i-1):
        print(end=str(num))
        num = num + 1
    print()
space = 1
for i in range(1, DiamondRow):
    for j in range(1, space+1):
        print(end = " ")
    space = space + 1
    num = 1
    for j in range(1, 2*(DiamondRow - i)):
        print(end=str(num))
        num = num + 1
    print() 