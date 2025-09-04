#Print the pattern
''' $ * * * *
    * $ * * *
    * * $ * *
    * * * $ *
    * * * * $'''
n=int(input("Enter Rows: "))
m=int(input("Enter Columns: "))
for i in range(0,n):
    for j in range(0,m):
        if(i==j):
            print("$",end=" ")
        else:
            print("*",end=" ")
    print()
    