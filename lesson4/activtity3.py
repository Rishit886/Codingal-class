print("Enter Marks Obtained in 4 Subjects: ")
math = int(input("Enter Maths: "))
english = int(input("Enter English: "))
science = int(input("Enter Science: "))
hindi = int(input("Enter Hindi: "))
sum = math + english + science + hindi
print("Sum of Math, English, Science, and Hindi is", sum)
perc = (sum/400)*100
print(perc)