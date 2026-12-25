# Written by: Mike Phillips
# M4 Assignment: Functions and Error Handling

import random  

# Initiate global variables
_user = ""

# Create constants
TIP_CONVERSION = .01




def main():

    global _user
    _user = input("Please enter your name\n")

    while True:
        userSelection = input(("Selection function\n" \
                        "1 - Tip calculator\n" \
                        "2 - Guess the number\n" \
                        "4 - Quit program\n"))

        if userSelection == "1":
            tip_calc()

        elif userSelection == "2":
            number_guesser()

        elif userSelection == "4":
            print("Goodbye")
            break

        else:
            print("Error - Unrecognized input")
    

def tip_calc():
    """
    Controls the tip calculator's function. Bill amount, number of
    customers, and percent of tip to be added are gathered from the
    user and outputs the calculated result.
    """

    billTotal = float(input("How much is the total bill?\n"))
    if valid_calc_value(billTotal):
        customers = int(input("How many people is the bill split between?\n"))

        if valid_calc_value(customers):
            tip = calculate_added_tip(billTotal, customers)
            result = "\n{}'s Bill Details\n" \
                    "Bill: ${}\n" \
                    "Added tip: ${}"

            if customers > 1:
                    result += " per person"

            result += "\nTotal bill: ${}\n"
            print(result.format(_user, billTotal, tip, (billTotal + (tip * customers))))




def calculate_added_tip(total, people = 1):
    """
    Requests the tip percent that is wanting to be paid, validates the value
    and does the calculation based on the inputs.

    total: The amount that the tip is calculated from
    people: Number of people the tip is split between (default 1)

    Returns the amount of tip to add to total
    """

    while True:
        try:
            percent = float(input("What percent tip would you like to leave?\n"))

            # Handle leaving no tip condition
            if percent == 0:
                return 0

            # Prevent negative values
            elif percent < 0:
                print("Error - Tip percent must be a positive value")

            # No exceptions, return tip
            else:
                return (total * (percent * TIP_CONVERSION)) / people
            
        except ValueError:
            print("Error - Tip percent must be a numeric value")

        except ZeroDivisionError:
            print("Error - Division by zero was detected")

    
def valid_calc_value(userInput):
    """
    Validates the input is not 0 or a negative value

    userInput: Value entered by user that is being validated

    Returns True/False if the input is valid
    """

    if userInput == 0:
        print("Error - Input value cannot be 0")
        return False
    
    elif userInput < 0:
        print("Error - Input must be a positive value")
        return False
    
    else:
        return True


def number_guesser():
    """
    Loops the number guesser function until the user is able to guess
    the random number that is generated.
    """

    # Setup variables and prompt user
    num = random.randint(1, 100)
    tries = 0
    print("A random integer has been generated between 1-100.\n" \
        "Do your best " + _user + " to guess it. Feedback will be provided\n")
    
    while True:
        try:
            guess = int(input("Guess #" + str(tries) + ": "))

            if guess_verification(guess, num):
                print("Congratulations " + _user + "! You win!!!")
                break

            # Tries counter
            else:
                tries += 1

        except ValueError:
            print("Error - Input must be an integer value")


def guess_verification(userNum, randNum):
    """
    Takes the user's guess and compares it to the random number that
    was generated.

    userNum: User's input guess
    randNum: Random number that was generated

    Returns True/False if the guessed number is a match
    """

    if userNum < randNum:
        print("Sorry, the number is larger")
        return False
    
    elif userNum > randNum:
        print("Sorry, the number is smaller")

    elif userNum == randNum:
        return True


# Execute the program
main()