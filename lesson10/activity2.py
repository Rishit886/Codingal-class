upper = int(input("Enter the upper range here: "))
lower = int(input("Enter the lower range: here "))
print("Number from lower", lower, "to uppper", upper)
for num in range(lower, upper + 1):
    if num > 1:
        for i in range(2,num):
            if (num % i) == 0:
                break
            else:
                print(num)