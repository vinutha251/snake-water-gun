import random

'''
1 for snake
-1 for water
0 for gun
'''

computer = random.choice([-1, 0, 1])
you = input("enter your choice (s/w/g): ")

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}

younum = youDict[you]

print(f"Computer chose: {reverseDict[computer]}")
print(f"You chose: {reverseDict[younum]}")

if(computer == younum):
    print("its tie!")
    
elif((computer -younum)==-1   or (computer-younum)==2):
    print("you loose")
else:
    print("you won!")