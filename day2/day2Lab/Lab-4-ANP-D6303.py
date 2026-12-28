# 4. Write a Python program to check whether a person is eligible for blood donation or not based on the following two conditions:
# - Condition 1: Person's age should be above 18.
# - Condition 2: Person's weight should be above 50.


age = int(input("Enter your age :-"))
weight = int(input("Enter your weight :-"))

if(age >= 18):
    if(weight > 50):
        print(f"Your weight is {weight}kg , your eligible for blood donation")
    else:
        print(f"Your weight is {weight}kg , your are not eligible for blood donation")
else:
    print("you age should be above 18")