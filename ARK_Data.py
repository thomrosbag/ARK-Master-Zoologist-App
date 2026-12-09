from ARK_Extractor import clear_screen
import csv
from pathlib import Path
database_path = Path(__file__).resolve().parent / "ARK_Database.csv"


def database():
    clear_screen()

    print("\t\t\t#####################")
    print("\t\t\t#        ARK        #")
    print("\t\t\t#       MASTER      #")
    print("\t\t\t#     ZOOÖLOGIST    #")
    print("\t\t\t#      TRACKER      #")
    print("\t\t\t#-------------------#")
    print("\t\t\t#     DATABASE      #")
    print("\t\t\t#-------------------#")
    print("\t\t\t#####################")

    print("\nWelcome to my creature archive, survivor!\n")
    print("=" * 60)
    print(f"{'ID':<5}{'Creature Name':<26}{'Diet':<17}{'Status'}")
    print("=" * 60)
    with open(database_path, 'r', encoding="utf-8-sig", newline="") as csvfile:
        reader = csv.reader(csvfile, delimiter=";")
        next(reader)  # Skip the header row
        for row in reader:
            print(f"{row[0]:<5}{row[1]:<26}{row[2]:<17}{row[6]}")
    print("=" * 60)
    print("\nNeed more information about a creature?")
    print("Use my Creature Search feature, survivor!")
    input("\nPress Enter to return to the main menu...")
    return