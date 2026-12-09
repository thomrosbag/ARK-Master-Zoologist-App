from ARK_Updater import mark_as_tamed
import csv
import os
from pathlib import Path
database_path = Path(__file__).resolve().parent / "ARK_Database.csv"


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def search_creature():
    while True:
        clear_screen()

        print("\t\t\t#####################")
        print("\t\t\t#        ARK        #")
        print("\t\t\t#       MASTER      #")
        print("\t\t\t#     ZOOÖLOGIST    #")
        print("\t\t\t#      TRACKER      #")
        print("\t\t\t#-------------------#")
        print("\t\t\t#  SEARCH CREATURE  #")
        print("\t\t\t#-------------------#")
        print("\t\t\t#####################")


        search_query = input("\nEnter the name of the creature you want to search for: ").strip().lower()

        with open(database_path, 'r', encoding="utf-8-sig") as f:
            reader = csv.reader(f, delimiter=";")
            next(reader, None)
            for row in reader:
                if row[1].strip().lower() == search_query:
                    print(f"\nName: {row[1]}.")
                    print(f"Diet: {row[2]}.")
                    print(f"Taming Method: {row[3]}.")
                    print(f"Preferred Food: {row[4]}.")
                    print(f"Special Method? {row[5]}")
                    print(f"Tamed: {row[6]}.")
                    print("----------------------------------")
                    print("\nSo, survivor. Would you like to:")
                    print(f"[1] Mark the {row[1]} as tamed?")
                    print("[2] Search for a different creature?")
                    print("[3] Return to the main menu?")

                    search_choice = input("\nEnter a number to continue: ")
                    break
            else:
                print(f"\nNo creature found with the name '{search_query}'. Please check your spelling and try again.")
                input("Press Enter to try again...")
                continue
        if search_choice == "1":
            mark_as_tamed(row[0])
            input("Press Enter to continue...")

        elif search_choice == "2":
            continue

        elif search_choice == "3":
            return

        else:
            print("Invalid choice, survivor!")
            input("Press Enter to continue...")