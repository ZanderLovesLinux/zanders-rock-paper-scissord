import os
import time
import random

def clearscreen():
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    clearscreen()
    r = "Rock"
    p = "Paper"
    s = "Scissors"


    def intro():
        global humove
        clearscreen()
        answer = input("Rock, paper, or scissors? Enter the first letter or the word you want to choose.\n")
        answer = answer.lower()
        if answer in ["r","rock"]:
            humove = (r)
        elif answer in ["p","paper"]:
            humove = (p)
        elif answer in ["s","scissors"]:
            humove = (s)
        else:
            clearscreen()
            print("That is not a valid choice")
            time.sleep(1)
            intro()
        
    def cpucho():
        global cpumove
        choice = random.randint(1,3)
        if choice == 1:
            cpumove = (r)
        if choice == 2:
            cpumove = (p)
        if choice == 3:
            cpumove = (s)
        else:
            print("What just happened    " + str(choice))
            #I'm going insane. The random function kept triggering the else statement, and if I just made the sle to reroll, it would always choose 3.
            #now the SECOND that I add a thing that prints choice, it works perfectly. Am I being gaslit???

    def battle():
        global result
        clearscreen()
        print("The human chose " + humove + "\n")
        print("The robot chose " + cpumove + "\n")

        def huvic():
            playagain = input("The human has won! Stupid robot.\n" + " Want to play again? Yes or no, or y/n\n")
            playagain = playagain.lower()
            while True:
                if playagain in ["y","yes","ye","yeah"]:
                    main()
                elif playagain in ["n","no","nah"]:
                    quit()
                else:
                    print("That is not yes, no, y, or n\n")

        def cpuvic():
            playagain = input("The robot has won! You're getting replaced by AI.\n" + " Want to play again? Yes or no, or y/n\n")
            playagain = playagain.lower()
            while True:
                if playagain in ["y","yes","ye","yeah"]:
                    main()
                elif playagain in ["n","no","nah"]:
                    quit()
                else:
                    print("That is not yes, no, y, or n\n")
        
        if humove == cpumove:
            playagain = input("It was a tie! Play again?\n")
            playagain = playagain.lower()
            while True:
                if playagain in ["y","yes","ye","yeah"]:
                    main()
                elif playagain in ["n","no","nah"]:
                    quit()
                else:
                    print("That is not yes, no, y, or n\n")
            main()
            print("I don't know how you're seeing this")
        elif humove == r and cpumove == p:
            cpuvic()
        elif humove == r and cpumove == s:
            huvic()
        elif humove == p and cpumove == r:
            huvic()
        elif humove == p and cpumove == s:
            cpuvic()
        elif humove == s and cpumove == r:
            cpuvic()
        elif humove == s and cpumove == p:
            huvic()
        else:
            print("wtf just happened")

    intro()
    cpucho()
    battle()

main()