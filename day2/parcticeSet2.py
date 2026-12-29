# if stmt

# if else

# if  elif else

# a = 100
# if (a == 100):
#     print("stmt1")

# if (a != 100):
#     print("stmt2")    

# if (a != 100):
#     print("stmt3")  
# else :
#     print("stmt4")     


# if (a != 100):
#     print("stmt100")  
# elif(a==1):   
#     print("stmt101")   
# elif(a==2):   
#     print("stmt101")  
# else :
#     print("stmt102")   

# if(a==a):
#     if(a==a):
#         print("my stmt")
# elif(0==0):
#         print("my stmt")     
# else :
#     print("my_stmt 2")        


#  Ternary Expressions  
# 1. Even or odd

# no = 6
# print("even") if (no%2 == 0) else print("odd")

# 2. chekc stud is pass or fail based on mark
# mark = 44
# print("student is pased ") if(mark > 50) else print("fail")

# ex - find beigger number from two 
# a = 100 and b = 300

# match case

# print("1. Monday")
# print("2. Tuesday")
# day = int(input("Enter your choice"))

# match(day):
#     case 1 :
#         print("Today is Monday")
#     case 2 :
#         print("Today is Tuewsday")
  
#     case _:
#           print("invalid number/choice")    

# choice = 2
# match(choice):
#     case 1 :
#         print("you have entered one")
#     case 2 :
#         print("you have entered two")
#     case 3 :
#             print("you have entered three")
#     case 4 :
#             print("you have entered four")    
#     case _:
#           print("invalid number/choice")        


# Day of the week: Take a number from 1 to 7 from the user
#  and use match case to print the day name (1 = Monday).
#  Print "Invalid day" for any other number.

# number = int(input("Enter your number and number, Should be in between 1 to 7 :-"))

# match(number):
#     case 1:
#         print("Today day is Monday")
#     case 2:
#         print("Today day is Tuesday")
#     case 3:
#         print("Today day is Wednesday")
#     case 4:
#         print("Today day is Thursday")
#     case 5:
#         print("Today day is Friday")
#     case 6:
#         print("Today day is Saturday")
#     case 7:
#         print("Today day is sunday")
#     case _:
#         print("Your enter invalid / number")
           



# Simple calculator: Take two numbers from end user and an operator (+, -, *, /) from the user,
#  then use match case to perform the operation. Handle division by zero and invalid operators.
# 1. addition  2. sub  3. mul

# num1 = int(input("Enter your first number :-"))
# num2 = int(input("Enter your second number :-"))

# opreation = input("Enter your operators like Addition, Subract, Multiply, Divison :- ")

# match(opreation):
#     case  "addition":
#         print(f"Addition of {num1} and {num2} is =",num1 + num2)
#     case  "subract":
#         print(f"subract of {num1} and {num2} is =",num1 - num2)
#     case  "multiply":
#         print(f"multiply of {num1} and {num2} is =",num1 * num2)
#     case  "divison":
#         print(f"divison of {num1} and {num2} is =",num1 / num2)
#     case _:
#         print("your enter Invalid opractions")

# Traffic light: Take a colour (red, yellow or green) from the user and use match case to print 
# "Stop", "Get ready" or "Go". Print "Invalid colour" for anything else.

# inputColor = input("Enter your traffic color in between this red yellow and green :- ")

# match(inputColor):
#     case "red":
#         print("Now you can Stop")
#     case "yellow":
#         print("Now you can Get ready")
#     case "green":
#         print("Now you can Go")
#     case _:
#         print("You enter invalid color in input")





# que1 : Use a for loop to print numbers from 1 to 10, but stop the loop with break when the number reaches 5.


# for i in range(1,10,1):
#     if i == 6:
#         break
#     print(i)





# que1 : Print numbers from 1 to 20, using continue to skip every number divisible by 3.

# for i in range(1,20,1):
#     if i%2 == 1 :
#         continue
#     print(i)

# # que3 : Loop from 1 to 5 and use pass when the number is 3. Print all the numbers and observe what pass does.

# for i in range(1,6,1):
#     if i == 3:
#         pass
#     print(i)


# que 4: Password check: Use a while loop to keep asking for a password. Use break when it is correct, and allow only 3 attempts.


# correctPassword = 2000
# attempt = 0


# while attempt < 3 :
#     inputPassword = int(input("Enter your password note only 3 attempy to try :- "))
#     attempt = attempt +1
#     if inputPassword == correctPassword :
#         print("You enter a correct password!!!!!!")
#         break
#     else:
#         print("You enter a wrong password Please try again")
# else:
#     print("Access block")


# que 5: Take a word from the user and loop through its letters. Print the first vowel and stop with break. If there is no vowel, print "No vowel found".

vowels = ["a","e","i","o","u"]



wordsInputs = input("Enter Your words :- ")

for wordsInputs in wordsInputs:
    if wordsInputs in vowels:
        print("First voewls is",wordsInputs)
        break
else:
    print("vowels not found")
 