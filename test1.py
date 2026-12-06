class_of_maths = {"Robert":60,"Emily":70,"Sam":80,"Julie":90,"Steve":100}
Robert_score = class_of_maths.get({"Robert" : 60})
Emily_score = class_of_maths.get({"Emily" : 70})
Sam_score = class_of_maths.get({"Sam" : 80})
Julie_score = class_of_maths.get({"Julie" : 90})
Steve_score = class_of_maths.get({"Steve" : 100})
max() = Steve_score
print(max())
min() = Robert_score
print(min())
student = int(input("Enter a student's name here: "))
if student == "Robert":
    print(Robert_score)
elif student == "Emily":
    print(Emily_score)
elif student == "Sam":
    print(Sam_score)
elif student == "Julie":
    print(Julie_score)
elif student == "Steve":
    print(Steve_score)
else:
    print("Sorry, but your student was not found")
total_marks_of_students = Robert_score + Emily_score + Sam_score+ Julie_score+ Steve_score
average_of_students = total_marks_of_students/5