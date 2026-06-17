def comp(text):
    cstr = ""
    count = 1
    curr = text[0]
    for i in range(1,len(text)):
        if(text[i] == curr):
            count+=1
        else:
            cstr+= str(count) + curr
            count = 1
            curr = text[i]
    cstr+= str(count) + curr
    return cstr
def dcomp(text):
    dstr = ""
    num = ""
    for i in range(len(text)):
        if(text[i].isdigit()):
            num+=text[i]
        else:
            cnt = int(num)
            dstr+= text[i] * cnt
            num = ""
    return dstr
str1 = "AAABBBCC"
c = comp(str1)
print(c)
d = dcomp(c)
print(d)
