import time
import consoleMod as Con
from login import logged_user, logged
import dbManager as dbmg
from student_db import student_db

def update_profile():
    global student_db
    if(logged):
        Con.clear()

        temp = list(student_db[logged_user].values())
        keys = list(student_db[logged_user].keys())
        Con.write("Select entry you want to update.")
        for i in range(1, 10):
            print(f"{i}. {format[i]}: {temp[i]}")
        option = input("Select option(1-10): ")
        print("-"*20)
        
        if(option in "1234567891011"):
            option = int(option)
        
        if(option in [1, 2, 3, 8, 9]):
            temp_str = input(f"Enter {format[option]}: ")
            student_db[logged_user][keys[option]] = temp_str
            Con.write("Updated.")
        elif(option == 4):
            temp_str = input("Enter Branch (CS|ES|AD|ME|CE): ")
            if(temp_str not in ["CS", "EC", "AD", "ME", "CE"]):
                Con.write("Invalid Branch.")
            else:
                student_db[logged_user][keys[option]] = temp_str
                Con.write("Updated Branch.")
        elif(option == 5):
            temp_str = input("Enter Enrollment No: ")
            if(temp[4] not in temp_str):
                Con.write("Branch does not match based on enrollment. Update Branch first.")
            else:
                student_db[logged_user][keys[option]] = temp_str
                Con.write("Updated Enrollment No.")
        elif(option in [6, 7,10]):
            temp_int = input(f"Enter {format[option]}: ")
            student_db[logged_user][keys[option]] = temp_int
            Con.write("Updated.")
        else:
            Con.write('Invalid Option.')
        dbmg.db_write(student_db)
    else:
        print("User not logged in.")
    time.sleep(2)