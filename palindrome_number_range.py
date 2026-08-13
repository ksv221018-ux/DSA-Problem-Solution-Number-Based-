start=int(input("Enter the Number:"))
end=int(input("Enter the Number:"))

for i in range(start,end+1):
    num=i
    rev=0
    temp=num
    while temp > 0:
        digit=temp%10
        rev=rev*10+digit
        temp=temp//10

    if rev==num:
        print(i)