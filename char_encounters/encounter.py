import random
from others.slowprint import slow_print
from char_encounters.npc import NPC
from char_actions.actions import (
    attack_action,
    defense_action,
    spell_cast,
    archer_action,
    rogue_attack
)


# =========================
# MONSTER ENCOUNTER
# =========================
def monster_encounter(Character):
 
    
    monsters = [

        {
            "name": "Bandit",
            "health": random.randint(70, 100),
            "strength": random.randint(5, 15)
        },

        {
            "name": "Goblin",
            "health": random.randint(50, 75),
            "strength": random.randint(10, 35)
        },

        {
            "name": "Undead",
            "health": random.randint(30, 100),
            "strength": random.randint(50, 60)
        },

        {
            "name": "Slime",
            "health": random.randint(10, 30),
            "strength": random.randint(1, 20)
        }
    ]

    monster = random.choice(monsters)
    monster_hp = monster["health"]

    slow_print(
        f"\nA {monster['name']} appears!"
    )

    while monster_hp > 0 and Character.health > 0:

        Character.stunned = False

        print("\n--- Battle ---")

        if Character.char_class == "Mage":
            print("1. Cast Spell")
        else:
            print("1. Attack")

        print("2. Defend")
        print("3. Health Potion")

        choice = input("Choose an Action: ")

        # ACTION
        if choice == "1":

            if Character.char_class == "Warrior":
                damage = attack_action(Character, monster)

            elif Character.char_class == "Mage":
                damage = spell_cast(Character, monster)

            elif Character.char_class == "Archer":
                damage = archer_action(Character, monster)

            elif Character.char_class == "Rogue":
                damage = rogue_attack(Character, monster)

            else:
                damage = 0

            monster_hp -= damage

        # DEFENSE
        elif choice == "2":

            Character.stunned = defense_action(
                Character,
                monster
            )

        # POTION
        elif choice == "3":

            if CharacCharacterhealth_pots > 0:

                CharacCharacterhealth += 30
                CharacCharacterhealth_pots -= 1

                slow_print(
                    "You restored 30 health!"
                )

            else:

                slow_print(
                    "You have no health potions!"
                )

        else:

            print("Invalid action.")
            continue


        # MONSTER ATTACK

        if not Character.stunned and monster_hp > 0:

            damage = (
                monster["strength"]
                + random.randint(1, 5)
            )

            Character.health -= damage

            slow_print(
                f"{monster['name']} attacks you "
                f"for {damage} damage!"
            )


    # RESULT

    if Character.health <= 0:

        slow_print(
            f"{Character.name} was defeated!"
        )

    else:

        slow_print(
            f"You defeated the {monster['name']}!"
        )

        Character.ExpGain(10)


# =========================
# NPC ENCOUNTER
# =========================

def npc_encounter(Character):

    npcs = [

        NPC(
            "Wandering Merchant",
            "merchant"
        ),

        NPC(
            "Old Villager",
            "villager"
        ),

        NPC(
            "Old Wizard",
            "Wanderer"
        )
    ]

    npc = random.choice(npcs)

    slow_print(
        f"\nYou meet {npc.name}!"
    )

    npc.interact(Character)


# =========================
# TREASURE ENCOUNTER
# =========================

def treasure_encounter(Character):

    treasure = random.randint(50, 1000)

    Character.coins += treasure

    slow_print(
        f"\nYou found {treasure} coins!"
    )

    slow_print(
        f"You now have {Character.coins} coins."
    )


# =========================
# RANDOM ENCOUNTER
# =========================

def encounter(Character):

    chance = random.random()

    if chance < 0.60:

        monster_encounter(Character)

    elif chance < 0.90:

        npc_encounter(Character)

    else:

        treasure_encounter(Character)