from others.slowprint import slow_print


class NPC:

    def __init__(self, name, role):
        self.name = name
        self.role = role

    def interact(self, user):

        if self.role == "merchant":

            slow_print(
                f"{self.name}: Would you like "
                f"to buy a health potion for 10 coins?"
            )

            if user.coins >= 10:

                choice = input(
                    "Buy potion? (yes/no): "
                ).lower()

                if choice == "yes":

                    user.health_pots += 1
                    user.coins -= 10

                    slow_print(
                        "You bought a health potion!"
                    )

        elif self.role == "villager":

            slow_print(
                f"{self.name}: Can you help me "
                f"carry these heavy sacks?"
            )

            if user.str >= 15:

                choice = input(
                    "Help the villager? (yes/no): "
                ).lower()

                if choice == "yes":

                    user.str += 10

                    slow_print(
                        "Your Strength increased by 10!"
                    )

        elif self.role == "Wanderer":

            slow_print(
                f"{self.name}: Take this gift!"
            )

            user.str += 5
            user.int += 5
            user.agi += 5
            user.dex += 5

            slow_print(
                "All your stats increased by 5!"
            )