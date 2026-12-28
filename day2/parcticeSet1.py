# # 1. Write a Python program to check whether a given number is even or odd.


# number = int(input("Enter Your Number :-"))

# if(number %2 ):
#     print(f"{number} is odd")
# else:
#     print(f"{number} is even")


# # 2. Write a Python program to find the largest number amongst three numbers (10, 20, 30).

# givenNumber = [10,20,30]
# tem = 0



# for number in givenNumber:
#     if number > 0:
#         tem = number

# print(f"The greater number is {tem}")

        

# # 3. Write a Python program to check whether a person is eligible for voting or not using input().

# age = int(input("Enter Your Age :-"))

# if( age >= 18):
#     print(f"Your age is {age}, you are eligible for voting")
# else:
#     print(f"Your age is {age}, you are not eligible for voting")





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

