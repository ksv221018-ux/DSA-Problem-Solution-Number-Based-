start=int(input("Enter the Number:"))
end=int(input("Enter the Number:"))

for i in range(start,end+1):
    num=i
    temp=num
    count=0
    while temp>0:
        digit=temp%10
        count=count+1
        temp=temp//10

    temp1=num
    sum=0
    while temp1>0:
        digit=temp1%10
        power=1
        for i in range(1,count+1):
            power=power*digit
        sum=sum+power
        temp1=temp1//10
    if sum==num:
        print(i)
