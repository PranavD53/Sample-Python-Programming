#Checking vowel or consonant
def isVowel(x):
    if(x=='a'or x=='e' or x=='i'or x=='o'or x=='u'):
        return "Is Vowel"
    else:
        return "Is Consonant"
print(isVowel('z'))

def fun(n):
    if(n>100):
        return n-5
    return fun(fun(n+11))
print(fun(45))