#no args no return
def add1():
    a=10
    b=20
    c=a+b
    print(c)
add1()

#with args no return
def add2(a,b):
    print(a+b)
add2(20,30)

#no args with return
def add3():
    return 20+40
print(add3())

#with args and return
def add4(a,b):
    return a+b
print(add4(20,60))

#Sorting based on secong element of tuple
x=[(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
s=sorted(x,key= lambda z:z[-1])
print(s)