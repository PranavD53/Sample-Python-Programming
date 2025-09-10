'''
You are building a simple E-commerce application in Python. The system should maintain a list of products available in the cart. Write a Python program to perform the following operations using Lists:
1.Add a product to the cart.
2.Remove a product from the cart 
3.Search for a product in the cart 
4.Display all products in the cart
5.Show the total number of products in the cart
 
Cart Operations:
1. Add Product
2. Remove Product
3. Search Product
4. Display Cart
5. Count Products
6. Sort the Cart
7. Clear the cart
8. Exit
 
Enter choice: 1
Enter product to add: Laptop
Product 'Laptop' added to cart.
 
Enter choice: 1
Enter product to add: Phone
Product 'Phone' added to cart.
 
Enter choice: 4
Cart: ['Laptop', 'Phone']
 
Enter choice: 3
Enter product to search: Phone
Yes, 'Phone' is in the cart.
 
Enter choice: 5
Total products in cart: 2
'''
def menu():
    x="Y"
    l=[]
    while(x=="Y"):
        c=int(input(("Enter your choice: ")))
        if(c==1):
            z=input("Enter product to add: ")
            l.append(z)
            print(f"Product {z} added to the cart")
        elif(c==2):
            z=input("Enter product to remove: ")
            if(len(l)!=0):
                l.remove(z)
                print(f"Product {z} removed from the cart")
            else:
                print("Cart is Empty")
        elif(c==3):
            z=input("Enter product to search: ")
            if(len(l)==0):
                print("Cart is Empty")
            elif(z in l):
                print(f'Yes, {z} is in the cart')
            else:
                print(f'No, {z} is not in the cart')
        elif(c==4):
            if(len(l)!=0):
                print(f"Cart:{l}")
            else:
                print("Cart is Empty")
        elif(c==5):
            if(len(l)!=0):
                print(f"Total products in cart:{len(l)}")
            else:
                print("Cart is Empty")
        elif(c==6):
            l.sort()
            print(f"Sorted: {l}")
        elif(c==7):
            l.clear()
            print("Cart is cleared")
        elif(c==8):
            break
        else:
            print("Enter Valid Option")
        v=input("Do you wish to continue(Y/N): ")
        x=v



print("Cart Operations:\n1. Add Product\n2. Remove Product\n3. Search Product\n4. Display Cart\n5. Count Products\n6. Sort The Cart\n7. Clear the Cart\n8. Exit")
menu()