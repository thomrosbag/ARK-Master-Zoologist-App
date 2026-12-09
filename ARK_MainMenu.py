import os

def main_menu():
      


      print("\t\t\t#####################")
      print("\t\t\t#                   #")
      print("\t\t\t#        ARK        #")
      print("\t\t\t#       MASTER      #")
      print("\t\t\t#     ZOOÖLOGIST    #")
      print("\t\t\t#      TRACKER      #")
      print("\t\t\t#                   #")
      print("\t\t\t#####################")

      print("\nWelcome to the ARK Master Zoologist Tracker (or AMZT for short)."
            "\n"
            "\nHere you can look up creatures, find taming information and track your achievement progress."
            "\nMy name is Terry, and I'm your AMZT assistant Dodo!"
            "\nMy main purpose is to help you complete the Master Zoologist achievement."
            "\nI provide basic creature and taming information and help you track your progress."
            "\n"
            "\nPlease keep in mind, survivor, that my archive is not a comprehensive ARK encyclopedia."
            "\nFor more detailed information, I recommend visiting the Official ARK Community Wiki:"
            "\nhttps://ark.wiki.gg/"
            "\n"
            "\nAMZT is an unofficial, fan-made application and is not affiliated with Studio Wildcard."
            "\n"
            "\nHappy taming, survivor!"          
            "\n#========================================#"
            "\n  [1] Progress."
            "\n  [2] Search Creature."
            "\n  [3] Database."
            "\n  [4] Random Creature Challenge!"
            "\n  [0] Exit"
            "\n#========================================#"
            "\n\t"         
            )
      menu_choice = input("\nPlease select a number: ")
      return menu_choice
