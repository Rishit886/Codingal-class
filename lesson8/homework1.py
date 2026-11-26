base = int(input("Enter the base number: "))
n = int(input("Enter the power(exponent): "))
result = 1
for i in range(n):
    result = result * base
print(base, "to the power of", n, "is:", result)