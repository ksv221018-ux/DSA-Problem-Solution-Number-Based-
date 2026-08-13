start = int(input("Enter the Number:"))
end = int(input("Enter the Number:"))

for i in range(start, end + 1):
    num = i
    square = num * num
    sum = 0

    while square > 0:
        digit = square % 10
        sum = sum + digit
        square = square // 10

    if sum == num:
        print(i)