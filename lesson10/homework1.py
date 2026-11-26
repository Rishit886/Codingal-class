deci = int(input("Enter a decimal number here: "))
temp = deci
binary = ""

# Handle the special case if the user enters 0
if deci == 0:
    binary = "0"

while deci > 0:
    remainder = deci % 2
    # Add the remainder to the front of our binary string
    binary = str(remainder) + binary
    deci = deci // 2

print("The binary of", temp, "is:", binary)
