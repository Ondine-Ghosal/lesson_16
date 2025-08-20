def rStr(s):
    if len(s) == 1:
        return s[0]
    
    firstchar = s[0]

    return rStr(s[1:]) + firstchar

s = 'Ankit Jadli'
print(rStr(s))