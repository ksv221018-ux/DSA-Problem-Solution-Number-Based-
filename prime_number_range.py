start=int(input("Enter the Number:"))
end=int(input("Enter the Number:"))

for i in range(start,end+1):
    num=i
    count=0
    for j in range(1,num+1):
        if num%j==0:
            count=count+1
    if count==2:
        print(i)