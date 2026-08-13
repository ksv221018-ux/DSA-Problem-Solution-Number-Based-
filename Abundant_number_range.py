start = int(input("Enter the Number:"))
end = int(input("Enter the Number:"))

for i in range(start, end + 1):
    num = i
    sum = 0

    for j in range(1, num):
        if num % j == 0:
            sum = sum + j

    if sum > num:
        print(i)