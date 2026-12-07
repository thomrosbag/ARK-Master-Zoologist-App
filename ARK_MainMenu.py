import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main_menu():
      clear_screen()


      print("\t\t\t#####################")
      print("\t\t\t#                   #")
      print("\t\t\t#        ARK        #")
      print("\t\t\t#       MASTER      #")
      print("\t\t\t#     ZOOÖLOGIST    #")
      print("\t\t\t#      TRACKER      #")
      print("\t\t\t#                   #")
      print("\t\t\t#####################")

      print("\nWelcome, to the one and only ARK MASTER ZOOÖLOGIST achievement tracker. (or AMZT for short)."
            "\n"
            "\nHere you can look up creatures and the information about taming them that you need for the achievement and keep track of your progress"
            "\n"
            "\n#==================================#"
            "\n\t[1] Progress."
            "\n\t[2] Search Creature."
            "\n\t[3] Database."
            "\n\t[4] Random Creature challenge!"
            "\n\t[0] Exit"
            "\n#==================================#"
            "\n\t"         
            )
      menu_choice = input("\nPlease select a number: ")
      return menu_choice
