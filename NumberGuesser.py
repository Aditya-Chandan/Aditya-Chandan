
import random

print("Welcome to Number Guesser")
b = True

while b:
    a = random.randint(1,10)
    attempt = 3
    while attempt>0:
        user = input("Enter a number from 1 to 10 or type exit:")

        if(user.lower()=="exit"):
            print("Thanks for playing.")
            b = False
            break
        if(not user.isdigit()):
            print("Invalid input.")
            continue

        user = int(user)

        if(user>a):
            attempt -= 1
            print("Too high")
        elif(user<a):
            attempt -= 1
            print("Too low")
        else:
            print("You Won!")
            break
    else:
        print("You are out of attempts! Try again.")