#  Written by: Mike Phillips
# M5 Assignment: Modular Programming

from questions import Questions
from scoring import Scoring
import random

# Initiate varbiables
_username = ""
score = Scoring()
quiz = Questions()

def main():
    """
    Provides and navigates the main menu selection
    """
    global _username
    _username = input("Hello, please enter a username\n")

    # Program loop
    while True:
        userInput = input("Welcome " + _username + " to the Quiz game\n" \
                        "1 - Start the game\n" \
                        "2 - Check previous scores\n" \
                        "3 - Quit game\n")

        # Program options
        if userInput == "1":
            game_start()

        elif userInput == "2":
            check_scores()

        elif userInput == "3":
            print("Goodbye")
            break

        else:
            print("Error - Input not recognized")

    
    
def game_start():   
    """
    Begins the quiz game. 10 questions are selected in a random order
    and shown to the user. If correct then their score in incremented
    and the game continues until there are no more available questions
    """

    # Setup function variables
    questCount = 1
    global quiz
    availQuestions = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    prompt = "Question #{}: {}\nChoices: {} "

    # Questions loop
    while True:
        # Random integer only uses question if it's still in availQuestions
        x = random.randint(0,9)
        if x in availQuestions:
            availQuestions.remove(x)

            # Loop if response was invalid
            while True:
                answer = input(prompt.format(questCount, quiz.questions[x]["question"], \
                                             quiz.questions[x]["choices"])).upper()
                response = score.check_answer(answer, quiz.questions[x]["answer"])

                # Invalid
                if response == -1:
                    print("Invalid answer, please use A, B, C, or D\n")

                # Wrong
                if response == 0:
                    print("Sorry, the answer was " + quiz.questions[x]["answer"] + "\n")
                    break

                # Correct
                if response == 1:
                    print("Correct!\n")
                    break
            questCount += 1

            # End game when available questions all used
            if not availQuestions:
                score.record_score(_username)
                break

    print("Quiz complete: Score = " + str(score.score))

        



def check_scores():
    """
    Calls Scoring() to have the current recorded scores returned
    and then prints the username and score to the screen
    """

    record = score.return_scores()

    # Cycles through each record
    for name, points in record:
        print(f"{name}: {points}")
        


# Executes the program
main()