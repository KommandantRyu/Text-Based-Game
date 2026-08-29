import time

from others.slowprint import slow_print
from char_encounters.encounter import encounter
from char_methods.character import Character

# ============================================================
# GAME
# ============================================================

class Game:

    def __init__(self):
        Character.name = None
        Character.char_class = None

    # =========================
    # CHARACTER CREATION
    # =========================

    def create_character(self, character):

        slow_print(
            "The Narrator: The sea, you either love it, "
            "or hate it."
        )

        time.sleep(1)

        slow_print(
            "The Narrator: The sea houses beautiful "
            "things, but also things better kept hidden."
        )

        time.sleep(1)

        slow_print(
            "The Narrator: Living in a beautiful lie "
            "is better than living in an ugly truth."
        )

        print()

        name = input(
            "Enter your character's name: "
        )

        char_class = input(
            "Choose your class "


            "(Warrior, Mage, Archer, Rogue): "
        )

        self.character = character(
            Character.name,
            Character.char_class
        )

        print(
            f"\n{name}"
            f"\nOccupation: {char_class}"
        )

        slow_print(
            f"\nGood Luck on your adventure, "
            f"{name}!"
        )

        self.character.ReviewStats()

        self.character.stat_distribution()


    # =========================
    # MAIN GAME LOOP
    # =========================

    def play(self):

        self.create_character(Character)

        while self.character.health > 0:

            print("\n====================")
            print("       MAIN MENU")
            print("====================")

            print("1. Travel")
            print("2. View Stats")
            print("3. Quit")

            choice = input(
                "Choose an action: "
            )

            if choice == "1":

                encounter(
                    self.character
                )

            elif choice == "2":

                self.character.ReviewStats()

            elif choice == "3":

                slow_print(
                    "Thanks for playing!"
                )

                break

            else:

                print("Invalid action.")


# ============================================================
# START GAME
# ============================================================

if __name__ == "__main__":

    game = Game()
    game.play()