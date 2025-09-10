'''A school stores student records as tuples in the format (roll_no, name, marks).
Write a Python program to:
Store the data of 5 students in a list of tuples.
Print the name of the student who scored the highest marks.
Print all students who scored more than 75 marks.'''
def inputs():
    l=[]
    for i in range(5):
        r=input("Enter roll number: ")
        n=input("Enter Name: ")
        m=int(input("Enter Marks: "))
        l.append((r,n,m))
    return l


def greater(a):
    for i in range(len(a)):
        if(a[i][2]>75):
            print(f"Name: {a[i][0]}\nRoll No.: {a[i][1]}\nMarks: {a[i][2]}")

def highest(a):
    for i in range(len(a)):
        max=a[0][2]
        x=0
        if(max<a[i][2]):
            max=a[i][2]
            x=i
    print(f"Name: {a[x][0]}\nRoll No.: {a[x][1]}\nMarks: {a[x][2]}")

x=inputs()
highest(x)
greater(x)