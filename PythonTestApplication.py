from os import error
from turtle import reset

import ModuleTest as TestingModule
import random
ImpossibleList = ["Vampire", "Dead", "Immortal"]
ShoppingList = ["Bread", "Milk", "Eggs"]
DoneShopping = False
ExitShopping = False
FuntionLoop = False

def AgeCalculator():
    print("This will see how old you are.")
    print("")
    BirthYear = int(input("What year were you born? "))
    CurrentYear = int(input("What year is it now? "))
    Birthday = CurrentYear - BirthYear
    print("You are " + str(Birthday) + " years old")

    if Birthday < 13:
        print("You are a child")

    if Birthday >= 13 and Birthday <18:
        print("You are a teenager")

    if Birthday >18:
        print("You are an adult")

    if Birthday >100:
        print("You are likely one of these " + str(ImpossibleList))

    if Birthday>1000:
        print("You might actually be " + ImpossibleList[2])

def ShoppingTime():
    DoneShopping = False
    while DoneShopping == False:
        print("Time for your shopping list")
        ShoppingListActions = input("What would you like to do with your shopping list? Only answer one of the following Add, Remove, View, Count, Exit ")
        if ShoppingListActions == "Add":
            AddToList = input("What would you like to add to the list? ")
            ShoppingList.append(AddToList)
        if ShoppingListActions == "Remove":
            RemoveFromList = input("What would you like to remove from the list? ")
            ShoppingList.remove(RemoveFromList)
        if ShoppingListActions == "View":
            print(ShoppingList)
        if ShoppingListActions == "Count":
            print("You have " + str(len(ShoppingList)) + " items on your shopping list")
        if ShoppingListActions == "Exit":
            DoneShopping = True
            print("\033c", end="") #Clears the screen
            return ShoppingList

def BandInfo():
    GunsNRoses = {
     "Singer" : "Axel Rose",
     "Lead Guitarist": "Slash",
     "Rhythm Guitarist" : "Izzy Stradlin",
     "Bassist" : "Duff McKagan",
     "Drummer" : "Steven Adler"
            }
    BandQuestion = input("Which Guns n Roses band member would you like the name of? ")
    if BandQuestion == "Singer":
        print(GunsNRoses["Singer"])
    elif BandQuestion == "Lead Guitarist":
        print(GunsNRoses["Lead Guitarist"])
    elif BandQuestion == "Rhythm Guitarist":
        print(GunsNRoses["Rhythm Guitarist"])
    elif BandQuestion == "Bassist":
        print(GunsNRoses["Bassist"])
    elif BandQuestion == "Drummer":
        print(GunsNRoses["Drummer"])
    else:
        print("You have either entered a invalid role or something invalid entirely")

def GuessingGame():
    RandomNum = random.randint(1,10)
    GuessingLoopEnd = False
    Score = 10
    while GuessingLoopEnd == False:
        UserGuess = int(input("Guess the number between 1-10? "))
        if UserGuess == RandomNum:
            print("Amazing your score is " + str(Score))
            GuessingLoopEnd = True
        elif UserGuess < RandomNum:
            print("You guessed too low, try again")
            Score = Score -1
        elif UserGuess > RandomNum:
            print("Your guess was too high, try again")
            Score = Score -1
        elif Score == 0:
            print("Sorry but your'e out of guesses, better luck next time.")
        else:
            print("Your input was incorrect!")

def RockPaperScissors():
    RandomNum = random.randint(1,3)
    RPS = input("Rock, Paper, Scissors? ")
    #Rock Logic
    if RPS == "Rock" and RandomNum == 1:
        print("Draw!")
    if RPS == "Rock" and RandomNum == 2:
        print("Paper beats rock, you lose!")
    if RPS == "Rock" and RandomNum == 3:
        print("Rock beats scissors, you win!")
    #Paper Logic
    if RPS == "Paper" and RandomNum == 1:
        print("Paper beats rock, you win!")
    if RPS == "Paper" and RandomNum == 2:
        print("Draw!")
    if RPS == "Paper" and RandomNum == 3:
        print("Scissors beats paper, you lose!")
    #Scissors Logic
    if RPS == "Scissors" and RandomNum == 1:
        print("Rock beats scissors, you lose!")
    if RPS == "Scissors" and RandomNum == 2:
        print("Scissors beats paper, you win!")
    if RPS == "Scissors" and RandomNum == 3:
        print("Draw!")

def ErrorTest():
    try:
        ErrorTesting = int(input("This input takes numbers only but you may try to break it "))
    except:
        print("You did not enter a whole number")
    finally:
        print("Whether you tried to break this or not it doesn't matter because this notices and handles the errors should they occur")

while FuntionLoop == False:
    FunctionAsk = input("What funtion would you like to run? Age Calculator, Shopping Time, Band Info, \n Guessing Game, Error Test, Rock Paper Scissors(Type RPS) or Clear Screen ")
    if FunctionAsk == "Age Calculator":
        AgeCalculator()
    elif FunctionAsk == "Shopping Time":
        ShoppingTime()
    elif FunctionAsk == "Band Info":
        BandInfo()
    elif FunctionAsk == "Guessing Game":
        GuessingGame()
    elif FunctionAsk == "Clear Screen":
        print("\033c", end="") #Clears the screen
    elif FunctionAsk == "RPS":
        RockPaperScissors()
    elif FunctionAsk == "Error Test":
        ErrorTest()
    else:
        print("Request is not valid")
        TestingModule.ExamplePrint()