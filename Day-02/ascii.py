#Print all ASCII characters with their values
def asciiv():
    for i in range(0,256):
        print(f"{chr(i)} and its value {i}")
asciiv()