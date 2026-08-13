start = int(input("Enter the Number:"))
end = int(input("Enter the Number:"))

for i in range(start, end + 1):
    num = i
    sum = 0
    temp = num

    while temp > 0:
        digit = temp % 10
        sum = sum + digit
        temp = temp // 10

    if num % sum == 0:
        print(i)