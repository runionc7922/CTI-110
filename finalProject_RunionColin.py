# Colin Runion
# December 8-10 2026
# Final Project: Text-Based Python Game
# Use of loops, functions, and module import to complete a program.
# Space Adventure - A simple text-based adventure game
# A retreating mothership is having a hyperdrive malfunction, and needs time to fix it. You have been dispatched to fend off enemy ships from finishing off the mothership.

import random
import time

# This function handles the battle encounter with an evil rabbit.
# It receives the fighter dictionary so it can access and modify the fighter's stats.
def battle_ship(fighter):

    print("*You begin to engage an enemy ship*")
    print()
    
    while fighter["hyperdrive progress"] < 100 and fighter["shields"] > 0 and fighter["mothership shields"] > 0:
    
        # Randomly determine whether the fighter destroys ship with no damage, sustains damage, or mothership takes damage.
        # random.choice() selects either 0, 1, or 2.
        fight = random.choice([0, 1, 2])

        if fight == 0:
            # If the result is 0, the fighter successfully destroys the enemy ship, as the hyperdrive nears closer to complete repair.
            print("*Enemy ship destroyed! Good job!*")
            time.sleep(1)
            # random.randint() generates a random damage value between 5 and 15.
            progress = random.randint(5, 15)
            print(f"*Progress on the hyperdrive has reached {progress}%!*")
            time.sleep(1)
            # Add to hyperdrive progress
            fighter["hyperdrive progress"] = fighter["hyperdrive progress"] + progress
            # Display the fighter's updated stats after the encounter.
            show_stats(fighter)
            time.sleep(1)

        if fight == 1:
            # If the result is 1, the enemy ship is destroyed, but the fighter is damaged.
            damage = random.randint(5, 15)
            print(f"*Enemy ship destroyed, but you took {damage} points of damage!*")
            time.sleep(1)
            # Subtract from fighter's health.
            fighter["shields"] = fighter["shields"] - damage
            show_stats(fighter)
            time.sleep(1)

        if fight == 2:
            # If the result is 2, the enemy ship is destroyed, but the mothership is damaged.
            damage = random.randint(5, 15)
            print(f"*Enemy ship destroyed, but the mothership took {damage} points of damage!*")
            time.sleep(1)
            # Subtract from mothership's health.
            fighter["mothership shields"] = fighter["mothership shields"] - damage
            show_stats(fighter)
            time.sleep(1)
    if fighter["hyperdrive progress"] >= 100:
        print(f"{fighter['name']}, the hyperdrive is complete! Let's get the hell outta here!")
        time.sleep(3)
        print("*You breathe a sigh of relief and enter the mothership, as it warps out of the battlefield and back to your base of operations.*")
        time.sleep(3)
        print("*Get some rest, soldier. You've earned it.*")
    if fighter["shields"] <= 0:
        print("*They're too much for you to handle, as your ship crashes down from damage taken, taking your life with it.*")
        time.sleep(3)
        print(f"Captain, {fighter['name']} is down and out!")
        time.sleep(3)
        print("Hmmm...then there's nothing else we can do.")
        time.sleep(3)
        print("*The mothership is able to leave, albeit more slowly and with most enemy ships downed.*")
        time.sleep(3)
        print("*You've lost your life, but your sacrifice will be remembered by the people on that ship.*")
    if fighter["mothership shields"] <= 0:
        print("*You managed to survive the onslaught, but the mothership you were supposed to defend was destroyed in the battle.*")
        time.sleep(3)
        print("*You're able to escape the battlefield, but with the guilt of your failure weighing over you, you are honorably discharged.*")
        time.sleep(3)
        print("*You've done what you could, but it's over now.*")

# This function creates the fighter.
# It asks the player for a name and stores the fighter's information
# inside a dictionary.
def create_fighter():

    # Ask the player what they want to name their character.
    fighter_name = input("*Enter the name of the last fighter* ")

    # Create a dictionary containing the fighter's starting information.
    # "name" stores the character's name.
    # "shields" stores the character's starting shields.
    # "mothership shields" stores the mothership's starting shields
    # "hyperdrive progress" stores the progress of fixing the hypderdrive
    fighter = {
        "name": fighter_name,
        "shields": 100,
        "mothership shields": 100,
        "hyperdrive progress": 0
    }

    # Return the completed fighter dictionary to whoever called this function.
    return fighter

# This function displays the fighter's current statistics.
# It loops through the dictionary and prints each key and its value.
def show_stats(fighter):

    print("---------------------------------------------")

    # .items() allows us to access both the keys and values in the dictionary.
    for k, v in fighter.items():
        print(f"{k}: {v}")

    print("---------------------------------------------")

# This is the main function that runs the game.
def main():

    print()
    print("[Alarms Blaring]")
    time.sleep(3)
    print("Ramirez, what is wrong?")
    time.sleep(3)
    print("It's the hyperdrive, Captain! It's been damaged in the battle! It will take us some time to fix it before we can retreat.")
    time.sleep(3)
    print("My god...who do we have left?")
    time.sleep(3)
    print("Just one man...")
    time.sleep(3)

    # Create the player's fighter and store the returned dictionary.
    fighter = create_fighter()

    print("*You receive a transmission in your ship*")
    # Pause the game for a few seconds for whatever reason, dialogue in this case.
    time.sleep(3)
    print(f"{fighter['name']}, we'll need some time before we can retreat. You need to fend off any ships gunning for us until then. Good luck.")
    time.sleep(3)
    print("*You steel your nerves, and head to your mothership's location*")
    time.sleep(3)
    print("SPACE ADVENTURE 🚀")
    time.sleep(3)
    # Display the fighter's starting statistics.
    show_stats(fighter)
    time.sleep(3)
    # Start the encounter with the fighter
    battle_ship(fighter)


# This checks whether the Python file is being run directly.
# If it is, the main() function starts the game.
if __name__ == "__main__":
    main()