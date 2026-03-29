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

# snake(1) beats water(-1)
# water(-1) beats gun(0)
# gun(0) beats snake(1)

if younum == computer:
    print("It's a tie!")

elif younum == 1 and computer == -1:
    print("You win! Snake drinks water 🐍")

elif younum == -1 and computer == 0:
    print("You win! Water rusts gun 💧")

elif younum == 0 and computer == 1:
    print("You win! Gun shoots snake 🔫")

else:
    print("You lose!")