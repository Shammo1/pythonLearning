f=open("practise1.txt","r")
data=f.read()
new_data=data.replace("python","JAVA")
print(new_data)

f=open("practise1.txt","w")
f.write(new_data)