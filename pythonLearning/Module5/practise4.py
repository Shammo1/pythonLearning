def word_appear_first(word):
    f=open("practise1.txt","r")
    lineNo=1
    for line in f:
        if(word in line):
            return lineNo
        else:
            lineNo+=1
    return -1
print(word_appear_first("learning"))