#Length of string
def length(x):
    c=0
    for _ in x:
        c+=1
    return c

x="ABCKDLSL"
print(length(x))