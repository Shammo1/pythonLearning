f=open("numberPractise.txt","r")
data=f.read()
nums=data.split(",")#list of sting 
cnt=0
for i in nums:
    if(int(i)%2==0):
        cnt+=1

print(cnt)