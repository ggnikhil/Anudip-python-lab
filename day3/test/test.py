from pathlib import Path

# def readPath():
#     print("reading path")

# def createFile():
#     print("you press 1")

# def readFile():
#     print("you press 2")

# def updateFile():
#     print("you press 3")

# def deleteFile():
#     print("you press 4")



# print("Press 1 is creating a file")
# print("Press 2 is reading a file")
# print("Press 3 is updating a file")
# print("Press 4 is deleting a file")

# inputNumber = int(input("Enter Your number :- "))

# match inputNumber:
#     case 1:
#         createFile()

#     case 2:
#         readFile()

#     case 3:
#         updateFile()

#     case 4:
#         deleteFile()

#     case _:
#         print("You enter Invalid number please enter number in between 1 to 4")



def readFilesAndFolder():
    path = Path(".")
    item = list(path.rglob("*"))
    for i in item :
        print(i)

readFilesAndFolder()