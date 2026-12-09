from ARK_Updater import mark_as_tamed
from ARK_Extractor import clear_screen
import csv
import random
from pathlib import Path
database_path = Path(__file__).resolve().parent / "ARK_Database.csv"

def rcc():
    while True:
        clear_screen()

        print("\t\t\t#####################")
        print("\t\t\t#        ARK        #")
        print("\t\t\t#       MASTER      #")
        print("\t\t\t#     ZOOÖLOGIST    #")
        print("\t\t\t#      TRACKER      #")
        print("\t\t\t#-------------------#")
        print("\t\t\t#       RANDOM      #")
        print("\t\t\t#      CREATURE     #")
        print("\t\t\t#      CHALLENGE    #")
        print("\t\t\t#-------------------#")
        print("\t\t\t#####################")

        print("\nThe Random Creature Challenge offer you a random creature to tame and track for the achievement. " \
        "You can choose to accept or decline the challenge.")
        untamed_creatures = []

        with open(database_path, 'r', encoding="utf-8-sig") as f:
            reader = csv.reader(f, delimiter=";")
            for row in reader:
                if row[6] == "Not Tamed":
                    untamed_creatures.append(row)

        if not untamed_creatures:
            print("Congratulations, survivor! You've tamed every creature!")
            input("Press Enter to return to the main menu...")
            return

        random_creature = random.choice(untamed_creatures)
        print(f"\nYour random creature challenge is to tame and track the {random_creature[1]}!")
        print("----------------------------------")
        print(f"\nName: {random_creature[1]}.")
        print(f"Diet: {random_creature[2]}.")
        print(f"Taming Method: {random_creature[3]}.")
        print(f"Preferred Food: {random_creature[4]}.")
        print(f"Special Method? {random_creature[5]}")
        print("----------------------------------")
        print("Good luck survivor! You will need it...")
        print("----------------------------------")
        print("[1] Accept the challenge?")
        print(f"[2] Generate a different random creature challenge?")
        print("[3] Return to the main menu?")
        challenge_choice = input("Choose a number to continue:")

        if challenge_choice == "1":
            print("\nChallenge accepted!")
            print("I'll be waiting for you, survivor!")

            while True:
                print(f"\nHave you successfully tamed the {random_creature[1]}?")
                print("[1] Yes, mark as tamed.")
                print("[2] No, return to the main menu.")

                result = input("\nChoose a number to continue: ").strip()

                if result == "1":
                    mark_as_tamed(random_creature[0])
                    input("Press Enter to return to the main menu...")
                    return

                elif result == "2":
                    print("Better luck next time, survivor!")
                    input("Press Enter to continue...")
                    return

                else:
                    print("Invalid choice, survivor!")

        elif challenge_choice == "2":
            continue

        elif challenge_choice == "3":
            return

        else:
            print("Invalid choice, survivor!")
            input("Press Enter to continue...")