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

    print("\n...")
    print("This feature is still under development, survivor!")
    print("Please check back later for updates.")
    input("\nPress Enter to return to the main menu...")
    return