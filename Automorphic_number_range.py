start = int(input("Enter the Number:"))
end = int(input("Enter the Number:"))

for i in range(start, end + 1):
    num = i
    square = num * num
    temp = num
    count = 0

    while temp > 0:
        count = count + 1
        temp = temp // 10

    power = 1

    for j in range(1, count + 1):
        power = power * 10

    if square % power == num:
        print(i)