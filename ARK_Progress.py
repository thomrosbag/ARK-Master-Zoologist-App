from ARK_Extractor import clear_screen
import csv
import random
from pathlib import Path
database_path = Path(__file__).resolve().parent / "ARK_Database.csv"


def progress():
    while True:
        clear_screen()

        print("\t\t\t#####################")
        print("\t\t\t#        ARK        #")
        print("\t\t\t#       MASTER      #")
        print("\t\t\t#     ZOOÖLOGIST    #")
        print("\t\t\t#      TRACKER      #")
        print("\t\t\t#-------------------#")
        print("\t\t\t#     PROGRESS      #")
        print("\t\t\t#-------------------#")
        print("\t\t\t#####################")

        tamed_creatures = []
        untamed_creatures = []

        with open(database_path, 'r', encoding="utf-8-sig") as f:
            reader = csv.reader(f, delimiter=";")
            next(reader)
            for row in reader:
                if row[6] == "Not Tamed":
                    untamed_creatures.append(row)
                elif row[6] == "Tamed":
                    tamed_creatures.append(row)

        tamed = len(tamed_creatures)
        untamed = len(untamed_creatures)
        total = tamed + untamed
        percentage = (tamed / total) * 100 if total > 0 else 0

        print("\nOf course, survivor!")
        print(f"\nRight now, your progress is {tamed}/{total}.")
        print(f"That means you are {percentage:.1f}% done!")
        print(f"You still need to tame {untamed} creatures.")
        print("-----------------------------------")
        print("\nThe creatures you still need to tame are:\n")

        for creature in untamed_creatures:
            print(f"- {creature[1]}")

        input("\nPress Enter to return to the main menu...")
        return