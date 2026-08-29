import random
from others.slowprint import slow_print


# =========================
# WARRIOR ATTACK
# =========================

def attack_action(Character, monster):

        slow_print("\n--- Choose an Attack ---")
        print("1. Spin")
        print("2. Slash")
        print("3. Jump Attack")

        choice = input("Choose an Attack: ")

        if choice == "1":

            damage = Character.str + random.randint(20, 40)

            slow_print(
                f"{Character.name} performs a Spin "
                f"for {damage} damage!"
            )

            return damage

        elif choice == "2":

            damage = Character.str + random.randint(40, 50)

            slow_print(
                f"{Character.name} performs a Slash "
                f"for {damage} damage!"
            )

            return damage

        elif choice == "3":

            damage = Character.str + random.randint(50, 75)

            if random.random() < 0.20:
                damage *= 2
                slow_print(
                    f"Critical Hit! {damage} damage!"
                )
            else:
                slow_print(
                    f"{Character.name} performs a Jump Attack "
                    f"for {damage} damage!"
                )

            return damage

        print("Invalid choice.")
        return 0


# =========================
# DEFENSE
# =========================

def defense_action(Character, monster):

    print("\n--- Defense Actions ---")
    print("1. Block")
    print("2. Parry")
    print("3. Dodge")

    choice = input("Choose a Defense: ")

    if choice == "1":

        success = random.random() < 0.60

        if success:
            slow_print(
                f"{Character.name} blocked the attack!"
            )
            return True

    elif choice == "2":

        success = random.random() < 0.60

        if success:
            slow_print(
                f"{Character.name} parried the attack!"
            )
            return True

    elif choice == "3":

        success = random.random() < (
            0.60 + Character.agi / 100
        )

        if success:
            slow_print(
                f"{Character.name} dodged the attack!"
            )
            return True

    slow_print("Defense failed!")
    return False


# =========================
# MAGE SPELLS
# =========================

def spell_cast(Character, monster):

    print("\n--- Choose a Spell ---")
    print("1. Fireball")
    print("2. Electrocute")
    print("3. Self Heal")
    print("4. Explosion")

    choice = input("Choose a Spell: ")

    if choice == "1":

        damage = random.randint(20, 40) + Character.int

        slow_print(
            f"Fireball deals {damage} damage!"
        )

        return damage

    elif choice == "2":

        damage = random.randint(25, 45) + Character.int

        slow_print(
            f"Electrocute deals {damage} damage!"
        )

        return damage

    elif choice == "3":

        heal = 15 + Character.int // 2
        Character.health += heal

        slow_print(
            f"You healed {heal} health!"
        )

        return 0

    elif choice == "4":

        damage = random.randint(50, 75) + Character.int

        slow_print(
            f"EXPLOSION deals {damage} damage!"
        )

        return damage

    print("Invalid spell.")
    return 0


# =========================
# ARCHER
# =========================

def archer_action(Character, monster):

    print("\n--- Archer Attacks ---")
    print("1. Shoot")
    print("2. Quick Shot")
    print("3. Multi-Shot")
    print("4. Piercing Shot")

    choice = input("Choose an Action: ")

    if choice == "1":
        damage = Character.dex + random.randint(10, 25)

    elif choice == "2":
        damage = Character.dex + random.randint(20, 25)

    elif choice == "3":
        damage = Character.dex + random.randint(40, 75)

    elif choice == "4":

        damage = Character.dex + random.randint(50, 100)

        if random.random() < 0.09:
            damage *= 2
            slow_print("Critical Hit!")

    else:
        print("Invalid attack.")
        return 0

    slow_print(
        f"{Character.name} deals {damage} damage!"
    )

    return damage


# =========================
# ROGUE
# =========================

def rogue_attack(Character, monster):

    print("\n--- Rogue Attacks ---")
    print("1. Backstab")
    print("2. Fan of Knives")
    print("3. Shadow Strike")
    print("4. Vanish and Ambush")

    choice = input("Choose an Action: ")

    if choice == "1":

        damage = Character.agi + random.randint(10, 25)

        if random.random() < 0.03:
            damage *= 2
            slow_print("Critical Hit!")

    elif choice == "2":

        damage = Character.dex + random.randint(30, 60)

    elif choice == "3":

        damage = (
            Character.agi
            + Character.str
            + random.randint(20, 50)
        )

        if random.random() < 0.099:
            damage *= 2
            slow_print("Critical Hit!")

    elif choice == "4":

        damage = (
            Character.agi
            + Character.str
            + random.randint(25, 100)
        )

        if random.random() < 0.01:
            damage *= 2
            slow_print("Critical Hit!")
        else:
            damage //= 2

    else:
        print("Invalid attack.")
        return 0

    slow_print(
        f"{Character.name} deals {damage} damage!"
    )

    return damage