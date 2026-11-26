num = int(input("Enter an integer input here: "))
t = num
numLen = 0
while t > 0:
    numLen = numLen +1
    t = int(t/10)
if numLen >=4:
    numLen = int(numLen/2)
    chk = 0
    while numLen > 0:
        rem = numLen % 10
        if chk == numLen:
            midOne = rem
        elif chk ==(numLen-1):
            midTwo = rem
            num = (num/10)
            chk = chk+1
            prod = midOne * midTwo
            print("\nProduct of Mid digits ("+str(midOne)+ "*"+str(midTwo+ ") =",prod))
else:
    print("\nIt's not a 4 or nore than 4-digit number!")