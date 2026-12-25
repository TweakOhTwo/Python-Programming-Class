# Written by: Mike Phillips
# M5 Assignment Module - Scoring

class Scoring:

    def __init__(self):
         self.score = 0

    def check_answer(self, userInput, answer):
        """
        Validates that the user's answer was acceptable and increments
        the score when needed.

        Returns 1 = Correct answer, 0 = Incorrect answer, -1 = Invalid input
        """
        if userInput in ["A", "B", "C", "D"]:
                if userInput == answer:
                     self.score += 1
                     return 1

                else:
                     return 0

        # Invalid response
        else:
            return -1


    def record_score(self, user):
        """
        Writes the user's name and score to a text file

        user: User's name
        """

        with open("recorded_scores.txt", "a") as file:
            file.write(f"{user},{self.score}\n")


    def return_scores(self):
        """
        Reads each of the records from a text file and saves them
        into a dictionary for the main module

        Returns the username and score records
        """

        scores = []
        try:
            with open("recorded_scores.txt", "r") as file:
                for record in file:
                    user, score = record.strip().split(",")
                    scores.append([user, score])

        except FileNotFoundError:
             print("File not found - No recorded scores were found")

        if not scores:
             print("File found - No recorded scores were found")

        return scores