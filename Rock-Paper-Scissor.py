import random

rand = random.randint(0,3)



def firstName(num):
    while True:
        print(" ")
        name = input(f"{num} player name: ")
        if name:
            return name
        print("The name can not be empty.")

def firstChoise(name):
    while True:
        print(" ")
        choise = input(f"{name} choose your weapon: ( rock / paper / scissor) ")
        if choise:
            return choise
        print("The answer can be only rock, paper or scissor.")

def secondChoise():
    options = ["rock", "paper", "scissor"]
    rand = random.randrange(3)
    return options[rand]

def checkRoundWinner(selectOne, selectTwo):
    if (selectOne == "rock" and selectTwo == "scissor") or (selectOne == "paper" and selectTwo == "rock") or (selectOne == "scissor" and selectTwo == "paper"):
        return 1
    elif (selectOne == "rock" and selectTwo == "paper") or (selectOne == "paper" and selectTwo == "scissor") or (selectOne == "scissor" and selectTwo == "rock"):
        return 2
    elif (selectOne == "paper" and selectTwo == "paper") or (selectOne == "rock" and selectTwo == "rock") or (selectOne == "scissor" and selectTwo == "scissor"):
        return 0

def restartGame():
    while True:
        answer = input("Do you want to play again the game? ( y / n ) ")
        if answer == "y":
            main()
            return False
        elif answer == "n":
            print("Thank you for playing!!")
            return False
        else:
            print("The answer must be `y` or `n`.")

def playGame(nameOne):
    rounds = 1
    playerOneScore = 0
    playerTwoScore = 0
    while True:
        print(" ")
        print(f"Round {rounds}")
        print(" ")
        print(f"{nameOne} score: {playerOneScore}")
        print(f"Computer score: {playerTwoScore}")
        playerOneSelect = firstChoise(nameOne)
        playerTwoSelect = secondChoise()
        print(" ")
        print(f"{nameOne} select as weapon the {playerOneSelect}")
        print(f"Computer select as weapon the {playerTwoSelect}")
        result = checkRoundWinner(playerOneSelect, playerTwoSelect)
        if result == 1:
            print(f"{nameOne} won!!")
            playerOneScore += 1
        elif result == 2:
            print("Computer won!!")
            playerTwoScore += 1
        elif result == 0:
            print("Draw")
        if playerOneScore == 3:
            print(f"{nameOne} won the Evil Computer!!")
            restartGame()
            break
        elif playerTwoScore == 3:
            print("HaHaHa Me and my computer army won!!")
            restartGame()
            break
        rounds += 1

def main():
    print("Welcome to the game Rock - Paper -Scissor!!!")
    print(" ")
    print("Rules")
    print(" ")
    gameRules = ["1. Single player game versus the computer.", "2. Write your name.", "3. Each round you choose between rock, paper and scissor.", "4. Winner is who will win 3 times."]
    for rule in gameRules:
        print(rule)
    print(" ")
    while True:
        answer = input("Are you ready to start? ( y / n) ")
        if answer == "y":
            break
        elif answer == "n":
            print("Quit")
            return
        else:
            print("The answer must to be `y` or `n`")
    firstPlayerName = firstName("Your")
    print(" ")
    print(f"{firstPlayerName} VS Computer")
    print(" ")
    playGame(firstPlayerName)


main()