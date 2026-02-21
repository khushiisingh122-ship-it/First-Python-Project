# 1 for snake
# -1 for water
# 0 for gun
#for now i am just keping it aside this is not solved yet so many confusions are here it is not running errors are also here
import random

computer = random.choice ([-1,0,1])
youstr = input("enter your choice: ")
youDict = {"s":1, "w": -1, "g":0}
reverseDict = {1:"snake", -1:"water", 0:"gun"}
you = youDict[youstr]

print(f"you chose {reverseDict[you]}\ncomputer chose {reverseDict[computer]}")

# if (computer == you):
#     print("draw")
# else:      
#     if(computer==-1 and you==1): #-2 computer- you a pattern is found out so we can make the program small
#         print("you win")
#     elif(computer ==-1 and you==0): #-1
#         print("you lose")
#     elif(computer == 1 and you==-1): #2
#         print("you lose")
#     elif(computer == 1 and you== 0):
#         print("you win")
#     elif(computer == 0 and you == -1):
#         print("you win")
#     elif(computer == 0 and you == 1):
#         print("you lose")   
#     else:
#         print("something went wrong") 

if((computer-you) == -1 or(computer-you) == 2):
    print("you lose")
else:
    print("you win")

