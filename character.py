# Written by: Mike Phillips
# M6 Assignment: Classes in Python


class Character:


    def is_alive(self):
        """
        Verifies health is above 0 or provides 'death' message

        Returns True to attack or False to prevent the attack
        """
        if self.health <= 0:
            print(f"{self.name} is dead and can't attack")
            return False
        else:
            return True

    def attack(self, enemy):
        """
        Character uses their 'power' to decrease the enemy's health
        """
        if self.is_alive():
            print(f"{self.name} attacks {enemy.name}")
            enemy.take_damage(self.power)


    def heal(self):
        """
        Calls the subclass to use their unique healing ability
        and increases their health for that amount
        """
        self.health += self.recover()
        print(f"{self.name} now has {self.health} Health")


    def take_damage(self, damage):
        """
        Decreases the health of the character that took damage.
        Health cannot fall below 0
        """
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} takes {damage} damage")
        print(f"{self.name} now has {self.health} Health")
