# Create a Python program that:

# 1. Takes a student's name as input.
# 2. Takes marks of 5 subjects from the user.
# 3. Stores all marks in a list.
# 4. Calculates the total marks and percentage.
# 5. Checks whether the student has passed or failed.

# Conditions:
# - Each subject has a maximum of 100 marks.
# - If any subject has less than 35 marks, the student fails.
# - If all subjects have 35 or more marks, the student passes.
# - If percentage is 75 or above, print "Distinction".
# - If percentage is 60 or above, print "First Class".
# - If percentage is 35 or above, print "Pass".
# - Otherwise, print "Fail".
   
# Expected output example:

# Enter student name: Rahul

# Enter marks:
# Subject 1: 80
# Subject 2: 75
# Subject 3: 65
# Subject 4: 90
# Subject 5: 70

# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

StudentName = input("Enter your name :- ")


marks = []

for i in range(1,6,1):
    inputMark = int(input(f"Enter your {i} Subject of Marks :-"))
    while inputMark > 100:
        print("marks shoube the less then 100")
        inputMark = int(input(f"Enter your {i} Subject of Marks :-"))
    marks.append(inputMark)



totalMarks = sum(marks)

outofMarks = (len(marks))*100

percentage = totalMarks/outofMarks * 100

Result = ""
Grade = ""

if percentage >= 75 :
    print("student is Distinction")
    Result = "pass"
    Grade= "Distinction"
elif percentage >= 60 :
    print("student is First Class ")
    Result = "pass"
    Grade= "first class"
elif percentage >= 35 : 
    print("student is pass")
    Result = "pass"
    Grade= "pass"
else:
    print("student is Fail")
    Result = "fail"
    Grade= "fail"


print(StudentName)
print(totalMarks)
print(percentage)
print(Result)
print(Grade)







    
