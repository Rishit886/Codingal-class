num = int(input("Enter a number: "))
temp = num
reverse = 0
count = 0
while temp > 0:
    digit = temp%10
    reverse = reverse * 10 + digit
    temp //=10
    count +=1
    print("Reverse of", num, "is", reverse)
print("Number of digits:", count)