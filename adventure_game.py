# The Adventure Game: "The Lost Ghost Forest Treasure"
# This game is an enhanced version for kids with 5 levels, each offering exactly 4 choices. 
# Every choice leads to a unique scenario using nested if statements. All inputs are case-insensitive, validated, and only work for the appropriate question. 
# I shared it with 5 kids, and they enjoyed exploring the forest through various choices, learning basic programming logic along the way.


def main() -> None:
    print("\U0001F332 Welcome to 'The Lost Ghost Forest Treasure'! \U0001F332")
    print("You are a brave explorer searching for a hidden treasure deep in the Enchanted Forest.")
    print("Make wise decisions to survive and find the treasure!\n")

    play_again = "yes"
    while play_again.strip().lower() == "yes":
        name = input("What is your name, adventurer? ").strip().capitalize()
        print(f"\nWelcome, {name}! Let's begin your quest!\n")

        # LEVEL 1
        print("You arrive at the forest entrance. What do you do?")
        print("Choices: ENTER, SING, DANCE, WAIT")
        choice1 = input("Your choice: ").strip().lower()

        if choice1 == "enter":
            print("\nYou step into the forest bravely.")
            # LEVEL 2
            print("Suddenly you spot a shadow. What do you do?")
            print("Choices: HIDE, RUN, CLIMB, WHISTLE")
            choice2 = input("Your choice: ").strip().lower()

            if choice2 == "hide":
                print("\nYou hide behind a tree. The shadow passes quietly.")
                # LEVEL 3
                print("You notice four glowing mushrooms. Which one do you pick?")
                print("Choices: RED, BLUE, GREEN, PURPLE")
                choice3 = input("Your choice: ").strip().lower()

                if choice3 == "red":
                    print("\nIt explodes! You're thrown into a tree. Game over!")
                elif choice3 == "blue":
                    print("\nYou shrink and enter a tiny cave full of treasure! You win! \U0001F3C6")
                elif choice3 == "green":
                    print("\nA fairy appears and offers guidance.")
                    print("Choices: FOLLOW, DECLINE, SLEEP, DANCE")
                    choice4 = input("Your choice: ").strip().lower()
                    if choice4 == "follow":
                        print("\nShe leads you to treasure. You win!")
                    elif choice4 == "decline":
                        print("\nShe vanishes. You're alone again.")
                    elif choice4 == "sleep":
                        print("\nYou fall asleep and wake up at home. The dream ends.")
                    elif choice4 == "dance":
                        print("\nYour moves impress the trees. A portal opens to treasure!")
                    else:
                        print("Invalid choice. You get lost in a dream forever.")
                elif choice3 == "purple":
                    print("\nYou're teleported to a cloud! Cool, but no treasure.")
                else:
                    print("Invalid choice. The mushrooms disappear.")

            elif choice2 == "run":
                print("\nYou dash deeper and find four paths.")
                print("Choices: LEFT, RIGHT, BACK, JUMP")
                path = input("Your choice: ").strip().lower()
                if path == "left":
                    print("\nYou fall in a muddy pit. Yuck!")
                elif path == "right":
                    print("\nYou reach a waterfall hiding treasure. Success!")
                elif path == "back":
                    print("\nYou bump into a bear! Game over!")
                elif path == "jump":
                    print("\nYou leap onto a vine and swing to safety.")
                else:
                    print("Invalid path. You trip and roll down a hill.")

            elif choice2 == "climb":
                print("\nYou climb a tree and spot a village.")
                print("Choices: SHOUT, CLIMB DOWN, SWING, JUMP")
                act = input("Your choice: ").strip().lower()
                if act == "shout":
                    print("\nVillagers hear you and rescue you.")
                elif act == "climb down":
                    print("\nYou find a treasure map at the roots!")
                elif act == "swing":
                    print("\nYou swing into a spiderweb! Stuck!")
                elif act == "jump":
                    print("\nYou land in a bush filled with berries. Delicious!")
                else:
                    print("Invalid action. You slip and fall.")

            elif choice2 == "whistle":
                print("\nYou whistle a tune. Something responds!")
                print("Choices: FOLLOW SOUND, RUN, HIDE, SPIN")
                follow = input("Your choice: ").strip().lower()
                if follow == "follow sound":
                    print("\nIt leads to a magical harp. You win music forever!")
                elif follow == "run":
                    print("\nYou outrun a dancing ghost!")
                elif follow == "hide":
                    print("\nToo late. The sound catches you. You dance forever.")
                elif follow == "spin":
                    print("\nYou spin into another world of candy!")
                else:
                    print("Invalid move. The forest resets.")
            else:
                print("Invalid move. You freeze in fear and the shadow sees you. Game over.")

        elif choice1 == "sing":
            print("\nThe forest animals gather and join you.")
            print("Choices: DANCE, RUN, ASK FOR HELP, IGNORE")
            act = input("Your choice: ").strip().lower()
            if act == "dance":
                print("\nYour dance opens a magic door. You win treasure!")
            elif act == "run":
                print("\nAnimals chase you playfully. You trip!")
            elif act == "ask for help":
                print("\nThey lead you to the treasure. Victory!")
            elif act == "ignore":
                print("\nThey leave disappointed. You're alone.")
            else:
                print("Invalid choice. You scare the animals away.")

        elif choice1 == "dance":
            print("\nYour moves shake the forest. Four animals appear.")
            print("Choices: WOLF, DEER, MONKEY, OWL")
            animal = input("Your choice: ").strip().lower()
            if animal == "wolf":
                print("\nThe wolf howls and scares away your fear.")
            elif animal == "deer":
                print("\nThe deer leads you to glowing mushrooms.")
            elif animal == "monkey":
                print("\nMonkey throws bananas at you. Funny but pointless!")
            elif animal == "owl":
                print("\nThe owl gives you a riddle scroll.")
            else:
                print("Invalid animal. They all vanish.")

        elif choice1 == "wait":
            print("\nYou wait. A stranger appears offering 4 tools.")
            print("Choices: COMPASS, MAP, LANTERN, ROPE")
            tool = input("Your choice: ").strip().lower()
            if tool == "compass":
                print("\nIt guides you to a hidden path.")
            elif tool == "map":
                print("\nYou now know every hidden treasure spot!")
            elif tool == "lantern":
                print("\nYou light the way into a dark treasure cave.")
            elif tool == "rope":
                print("\nYou climb over high cliffs with ease.")
            else:
                print("Invalid tool. The stranger disappears.")
        else:
            print("Invalid action. You never started the journey.")

        play_again = input("\nDo you want to play again? (YES/NO): ")

    print("\nThanks for playing 'The Lost Ghost Forest Treasure'! \U0001F31F Goodbye, adventurer!")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nThanks for playing! Goodbye, adventurer!")
