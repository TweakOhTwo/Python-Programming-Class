# Written by: Mike Phillips
# M6 Assignment: Classes in Python


from character import Character

class Wizard(Character):


    def __init__(self, name, health, power, magic):
        self.name = name
        self.health = health
        self.power = power
        self.magic = magic


    def __str__(self):
        return f"{self.name}\nHealth:{self.health} \
            \nPower:{self.power}\nMagic:{self.magic}"


    def recover(self):
        """
        Wizard's unique healing ability

        Returns the healing value
        """
        print(f"{self.name} casts Heal and recovers 30 Health")
        return 30


    def fireball(self, enemy):
        """
        Wizard's special ability that uses magic stat for damage
        """
        print(f"{self.name} casts Fireball")
        enemy.take_damage(self.magic)