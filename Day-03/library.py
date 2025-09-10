'''

You are building a Library Management System in Python. The system should store books in a dictionary where:
Key → Book ID
Value → Book Title
Write a Python program to perform the following operations using Dictionaries:
Add a book to the library (Book ID, Title).
Remove a book using Book ID.
Search for a book by Book ID and display the title.
Update the title of a book (e.g., correction in title).
Display all books in the library.
Count the total number of books in the library.
Check if a book title exists in the library (reverse lookup).
 '''
def libmenu():
    x="Y"
    d={}
    while(x=="Y"):
        c=int(input(("Enter your choice: ")))
        if(c==1):
            z1=input("Enter book id to add: ")
            z2=input("Enter book title to add: ")
            d[z1]=z2
            print(f"{z2} added to the library")
        elif(c==2):
            z=input("Enter book id to remove: ")
            if(len(d)!=0):
                d.pop(z)
                print(f"Book {d[z]} is removed from the library")
            else:
                print("Library is Empty")
        elif(c==3):
            z=input("Enter book id to search: ")
            if(len(d)==0):
                print("Library is Empty")
            elif(z in d.keys()):
                print(f'Yes, {d[z]} is in the library')
            else:
                print(f'No, such book is in the library')
        elif(c==4):
            z1=input("Enter book id: ")
            z2=input("Enter new title: ")
            if(z1 in d.keys()):
                d[z1]=z2
                print("Updated")
            else:
                print("Book not available")
        elif(c==5):
            if(len(d)!=0):
                print(f"Total books in library:{d}")
            else:
                print("Library is Empty")
        elif(c==6):
            print("Number of books are :",len(d))
        elif(c==7):
            z=input("Enter book title: ")
            if(z in d.values()):
                print(f"{z} is in the Library")
            else:
                print(f"{z} is not in the Library")
            
        elif(c==8):
            break
        else:
            print("Enter Valid Option")
        v=input("Do you wish to continue(Y/N): ")
        x=v



print("Library Operations:\n1. Add Book\n2. Remove Book\n3. Search Book\n4. Update Title\n5. Display\n6. Count total books\n7. Check Book Title\n8. Exit")
libmenu()