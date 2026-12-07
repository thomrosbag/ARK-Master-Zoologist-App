from ARK_Extractor import search_creature, clear_screen
from ARK_MainMenu import main_menu
from ARK_RCC import rcc
from ARK_Progress import progress

while True:
    clear_screen()
    choice = main_menu()

    # [1] Progress
    if choice == "1":
        progress()

    # [2] Search Creature
    elif choice == "2":
        search_creature()

    # [3] Database
    elif choice == "3":
        print("I'm still working on that feature, survivor!")
        input("Press Enter to continue...")

    # [4] Random Creature Challenge
    elif choice == "4":
        rcc()

    # [0] Exit
    elif choice == "0":
        print("\nUntil we meet again, survivor.")
        input("Press Enter to exit...")
        break

    # Invalid input
    else:
        print("Invalid choice, survivor!")
        input("Press Enter to continue...")