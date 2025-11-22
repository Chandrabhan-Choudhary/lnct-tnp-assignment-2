import time
import student_db as sdb
import consoleMod as Con
from login import logged_user, logged

def show_profile():
    if(logged):
        Con.clear()
        temp = list(sdb.student_db[logged_user].values())
        Con.write(temp[1]+"'s Profile")
        print("-"*20)
        for i in range(1, 11):
            print(f"{format[i]}: {temp[i]}")
        input("Press enter to go back.")
    else:
        print("User not logged in.")
        time.sleep(2)