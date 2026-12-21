word="learning"
f=open("practise1.txt","r")
data=f.read()
if(data.find(word)!=-1):
    print("Found")
else:
    print("Not found")