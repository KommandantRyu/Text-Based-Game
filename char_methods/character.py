import random
from others.slowprint import slow_print

class Character:

    def __init__(self, name, char_class):
        self.name = name
        self.char_class = char_class

        self.level = 1
        self.exp = 0
        self.health = 100

        self.str = 10
        self.int = 10
        self.agi = 10
        self.dex = 10

        self.stat_p = 6
        self.health_pots = 300
        self.coins = 200
        self.stunned = False

        # Class bonuses
        if char_class == "Warrior":
            self.str += 5
            self.health += 10

        elif char_class == "Mage":
            self.int += 10
            self.health -= 30

        elif char_class == "Archer":
            self.agi += 10
            self.health -= 40
            self.dex += 30

        elif char_class == "Rogue":
            self.agi += 15
            self.dex += 10

        self.health += self.dex

    # =========================
    # METHODS
    # =========================

    def levelup(self):
        self.level += 1
        self.stat_p += 2
        self.health += 10 + self.dex

        print(
            f"{self.name} Leveled Up to Level "
            f"{self.level}!!"
        )

    def stat_distribution(self):

        if self.stat_p <= 0:
            print("You have no stat points to spend.")
            return

        print(
            f"You have {self.stat_p} stat points to distribute."
        )

        while self.stat_p > 0:

            print("\nCurrent Stats:")
            print(f"1. Strength: {self.str}")
            print(f"2. Intelligence: {self.int}")
            print(f"3. Agility: {self.agi}")
            print(f"4. Dexterity: {self.dex}")
            print("5. Stop")

            choice = input("Choose a stat: ")

            if choice == "1":
                self.str += 1
                self.stat_p -= 1

            elif choice == "2":
                self.int += 1
                self.stat_p -= 1

            elif choice == "3":
                self.agi += 1
                self.stat_p -= 1

            elif choice == "4":
                self.dex += 1
                self.stat_p -= 1

            elif choice == "5":
                break

            else:
                print("Invalid input.")

    def ReviewStats(self):

        print("\n--- Stats ---")
        print(f"Class: {self.char_class}")
        print(f"Level: {self.level}")
        print(f"Health: {self.health}")
        print(f"Coins: {self.coins}")
        print(f"Strength: {self.str}")
        print(f"Intelligence: {self.int}")
        print(f"Agility: {self.agi}")
        print(f"Dexterity: {self.dex}")
        print(f"Experience: {self.exp}")
        print(f"Health Potions: {self.health_pots}")
        print(f"Stat Points: {self.stat_p}")

    def ExpGain(self, amount):

        self.exp += amount

        if self.exp >= 100:
            self.exp -= 100
            self.levelup()

            slow_print(
                f"{self.name} reached Level "
                f"{self.level}!"
            )