import sys

def intro():
    print("Welcome to the Adventure Game!")
    print("You find yourself at the entrance of a dark cave.")
    print("Do you want to ENTER the cave or WALK AWAY?")
    choice = input("> ").strip().lower()
    if choice == "enter":
        cave_entrance()
    elif choice == "walk away":
        print("You walk away safely. Maybe next time you'll be braver!")
        sys.exit()
    else:
        print("Invalid choice. Try again.")
        intro()

def cave_entrance():
    print("\nYou step inside the cave. It's cold and damp.")
    print("You see a faint light to the LEFT and hear water dripping to the RIGHT.")
    print("Do you go LEFT or RIGHT?")
    choice = input("> ").strip().lower()
    if choice == "left":
        treasure_room()
    elif choice == "right":
        dragon_room()
    else:
        print("Invalid choice. Try again.")
        cave_entrance()

def treasure_room():
    print("\nYou find a room filled with glittering treasure!")
    print("But there's a sleeping goblin. Do you STEAL the treasure or LEAVE quietly?")
    choice = input("> ").strip().lower()
    if choice == "steal":
        print("The goblin wakes up! You run for your life, dropping all the treasure.")
        print("You barely escape. Maybe next time you'll be luckier!")
        sys.exit()
    elif choice == "leave":
        print("You leave quietly, respecting the goblin's sleep. Good choice!")
        print("You exit the cave, feeling proud of your decision.")
        sys.exit()
    else:
        print("Invalid choice. Try again.")
        treasure_room()

def dragon_room():
    print("\nYou enter a chamber and see a sleeping dragon!")
    print("Do you try to SNEAK past it or RUN away?")
    choice = input("> ").strip().lower()
    if choice == "sneak":
        print("You move silently... and escape with your life! You find a hidden exit.")
        print("Congratulations, you survived the adventure!")
        sys.exit()
    elif choice == "run":
        print("The dragon wakes up and chases you out of the cave!")
        print("You live to tell the tale, but with no treasure.")
        sys.exit()
    else:
        print("Invalid choice. Try again.")
        dragon_room()

if __name__ == "__main__":
    intro()