#Display all alphabets from a to z
def show():
    c='a'
    while c<='z':
        print(c,end=" ")
        c=chr(ord(c)+1)
show()