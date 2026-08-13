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

    product = 1
    temp1 = num

    while temp1 > 0:
        digit = temp1 % 10
        product = product * digit
        temp1 = temp1 // 10

    if sum == product:
        print(i)