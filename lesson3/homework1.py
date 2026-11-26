test_dict = {'Codingal':3, 'is':2, 'best':2, 'Coding':1}
print("The original dictionary", test_dict)
target = int(input("Enter the value that you want to check the frequency of: "))
count = 0
for key in test_dict:
    if test_dict[key]== target:
        count +=1
print("Frequency of", target, "is", count)