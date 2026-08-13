start = int(input("Enter the Number:"))
end = int(input("Enter the Number:"))

for i in range(start, end + 1):
    num = i

    if num % 7 == 0 or num % 10 == 7:
        print(i)