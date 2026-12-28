# 3. Write a Python program to check whether a person is eligible for voting or not using input().

age = int(input("Enter Your Age :-"))

if( age >= 18):
    print(f"Your age is {age}, you are eligible for voting")
else:
    print(f"Your age is {age}, you are not eligible for voting")