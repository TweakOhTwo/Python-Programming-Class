# Written by: Mike Phillips
# M6 Assignment: Classes in Python

from barbarian import Barbarian
from wizard import Wizard


def main():
    """
    Runs the main menu and actions within the battle
    """
    
    barbarian1 = Barbarian("Kratos", 150, 30, 10)
    wizard1 = Wizard("Dumbledore", 115, 20, 40)

    while True:
        userInput = input("\nPlease select a battle action\n" \
                            "1 - Barbarian attack\n" \
                            "2 - Wizard attack\n" \
                            "3 - Use Barbarian special\n" \
                            "4 - Use Wizard special\n" \
                            "5 - Heal both\n" \
                            "6 - Barbarian stats\n" \
                            "7 - Wizard stats\n" \
                            "8 - Quit\n")

        match userInput:
            case "1":
                barbarian1.attack(wizard1)

            case "2":
                wizard1.attack(barbarian1)

            case "3":
                barbarian1.heavy_swing(wizard1)

            case "4":
                wizard1.fireball(barbarian1)

            case "5":
                barbarian1.heal()
                wizard1.heal()

            case "6":
                print(barbarian1)

            case "7":
                print(wizard1)

            case "8":
                print("Goodbye")
                break

# Executes the program
main()