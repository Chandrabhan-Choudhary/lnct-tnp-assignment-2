import time
from login import logged_user, logged
def logout():
    global logged_user, logged
    print("-"*20)
    choice = input("Do you really want to logout?[y]: ").lower()
    if(choice == "y"):
        logged_user = ""
        logged = False
        print("Logging out..")
    else:
        print("Going back to main menu.")
    time.sleep(2)