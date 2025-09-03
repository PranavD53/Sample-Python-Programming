def preLetterCase(s,c):
    j=0
    for i in s:
        if(c.lower()==i or c.upper()==i):
            break
        j+=i
    res= s[:j].lower()+s[j:].upper()
    return res
print(preLetterCase("Keep trying","k"))
    