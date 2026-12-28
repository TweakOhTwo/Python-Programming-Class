# Written by: Mike Phillips
# M6 Assignment: Classes in Python


from character import Character

class Barbarian(Character):


    def __init__(self, name, health, power, armor):
        self.name = name
        self.health = health
        self.power = power
        self.armor = armor


    def __str__(self):
        return f"{self.name}\nHealth:{self.health} \
              \nPower:{self.power}\nArmor:{self.armor}"


    def recover(self):
        """
        Barbarian's unique healing ability
        """
        print(f"{self.name} uses bandages to recover 20 Health")
        return 20


    def heavy_swing(self, enemy):
        """
        Barbarian's special attack with a damage multiplier
        """
        print(f"{self.name} uses Heavy Swing")
        enemy.take_damage(self.power * 1.5)

    