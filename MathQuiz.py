import random

def Welcome():
    print("Welcome to the Math Quiz!")
    print("You will be given 5 random math questions to answer, at the end of the quiz, your score will be displayed.")
    loop = True
    while loop:
        permission = input("Do you want to start the quiz? (yes/no): ")
        if(permission.lower()!="yes" and permission.lower()!="no"):
            print("Invalid input.")
        else:
            loop = False
    return permission

def Questions():
    score = 0
    ans = None
    for i in range(5):
        loop = True
        a = random.randint(1,15)
        b = random.randint(1,15)
        op = random.choice(['+', '-', '*'])
        while loop:
            if (op=='+'):
                ans = a+b
            elif(op=='-'):
                ans = a-b
            elif(op=='*'):
                ans = a*b
            user = input("What is "+str(a)+" "+op+" "+str(b)+"?")
            if(user.lower()=="exit"):
                print("Thanks for playing!")
                loop = False
                return score
            else:
                try:
                    guess = int(user)
                except ValueError:
                    print("Invalid input. Try again.")
                    loop = True
                else:
                    if(guess==ans):
                        print("Correct!")
                        score += 1
                        loop = False
                    else:
                        print("Wrong! The correct answer is ",ans,".")
                        loop = False
    return score

def End(score):
    print("Thanks for playing! Your score is ",score,".")
    loop = True
    while loop:
        restart = input("If you wish to play again type continue or exit to stop playing.")
        if(restart.lower()!="continue" and restart.lower()!="exit"):
            print("Invalid input.")
        else:
            loop = False
    return restart

def Main():
    a = True
    permission = Welcome()
    if(permission.lower()=="yes"):
        while a:
            score = Questions()
            restart = End(score)
            if(restart.lower() == "continue"):
                a = True
            elif(restart.lower()=="exit"):
                print("Thanks for playing! Come again.")
                a = False
            else:
                break
    elif(permission.lower()=="no"):
        print("Thanks for playing! Come again.")

Main()