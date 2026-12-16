# Written by: Mike Phillips
# M3 Assignment: Decisions and Loops

import random
import math

def main():
    #Cycle through the main menu selection
    while True:
        userInput = input("\nWhich option would you like? Type the " \
                        "name or number\n" \
                        "1. 'Rules' - Which gesture wins/loses\n" \
                        "2. 'Game' - Rock Paper Scissors, Win 3\n" \
                        "3. 'Factors' - Display all factors for int\n" \
                        "4. 'Quit' - Exit the program\n")

        # Display rules
        userInput = userInput.lower()
        if userInput == "rules" or userInput == "1":
            rules_output()

        # Play game
        elif userInput == "game" or userInput == "2":
            game()

        # Show factors
        elif userInput == "factors" or userInput == "3":
            factorInput = input("Type a positive integer to find " \
                        "its factors\n")
            #Catch non-integers
            try:
                factors(int(factorInput))
            except ValueError:
                print(factorInput + " is not an integer")

        # Exit program loop
        elif userInput == "quit" or userInput == "4":
            break
    
        else:
            bad_input()


# Give options for Rock Paper Scissors rules
def rules_output():
    while True:
        ruleInput = input("\nWhich input result would you like?:\n" \
                        "1. Rock\n2. Paper\n3. Scissors\n4. Quit\n")

        ruleInput = ruleInput.lower()
        if ruleInput == "rock" or ruleInput == "1":
            rules("Rock", "Scissors", "Paper")
        elif ruleInput == "scissors" or ruleInput == "2":
            rules("Scissors", "Paper", "Rock")
        elif ruleInput == "paper" or ruleInput == "3":
            rules("Paper", "Rock", "Scissors")
        elif ruleInput == "quit" or ruleInput == "4":
            break
        else:
            bad_input()


# Gives results of chosen Rock, Papers, Scissors throw
def rules(thrown, win, lose):
    output = "If you throw {}, then you would beat {} but lose to {}"
    print(output.format(thrown, win, lose))


# Starts Rock, Paper, Scissors game
# Exit after 3 wins or when 'quit' is typed
def game():
    wins = 0

    # Repeat till win or break
    while wins < 3:
        computerValue = random.randint(1,3)
        gameInput = input("\nYour current Win count is " + str(wins) \
                          + "\n(Need 3 to win)" \
                          "\nWhich sign would you like to throw?\n" \
                    "1. Rock\n2. Paper\n3. Scissors\n4. Quit\n")
        gameInput = gameInput.lower()

        # Evaluate results
        if gameInput == "rock" or gameInput == "1":
            wins += game_output(1, computerValue)
        elif gameInput == "paper" or gameInput == "2":
            wins += game_output(2, computerValue)
        elif gameInput == "scissors" or gameInput == "3":
            wins += game_output(3, computerValue)
        elif gameInput == "quit" or gameInput == "4":
            print("Game over")
            break
        else:
            bad_input()

        # Check win condition
        if wins == 3:
            print("Congratulations! You win!!!")


# Compares player and computer inputs and returns win incrementation
def game_output(player, computer):
    # Check tie condition first to remove needing further checks
    if player == computer:
        print("There was a tie! Keep trying")
        return 0

    # Player throws Rock conditions
    elif player == 1:
        if computer == 2:
            print("Sorry, Rock loses to Paper... Try again")
            return 0
        elif computer == 3:
            print("Your Rock beats their Scissors!")
            return 1

    # Player throws Paper conditions
    elif player == 2:
        if computer == 1:
            print("Your Paper beats their Rock!")
            return 1
        elif computer == 3:
            print("Sorry, Paper loses to Scissors... Try again")
            return 0

    # Player throws Scissors conditions
    elif player == 3:
        if computer == 1:
            print("Sorry, your Scissors loses to Rock... Try again")
            return 0
        elif computer == 2:
            print("Your Scissors beats their Paper!")
            return 1


def factors(input):
    if input < 1:
        print("Please enter a value larger than 0")

    else:
        factorFound = False
        for i in range(2, math.trunc(input/2)):
            result = input / i

            #Check there is no remainder, they are not the same number
            #and if 'i' is less than result then it will be a repeat
            if input % i == 0 and input != i and i < result:
                outputFactor = "{} and {} are factors of {}"
                print(outputFactor.format(i, math.trunc(result), input))
                factorFound = True

        if factorFound == False:
            print(str(input) + " is prime!")


# Error output for an unrecognized response
# Print statement made in its own function for conformity and typing ease
def bad_input():
    print("Input not recognized")


# Execute the program
main()
