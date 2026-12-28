# 2. Write a Python program to find the largest number amongst three numbers (10, 20, 30).

givenNumber = [10,20,30]
tem = 0



for number in givenNumber:
    if number > 0:
        tem = number

print(f"The greater number is {tem}")