import consoleMod as Con
import student_db as sdb
from registration import register
import login 
from showProfile import show_profile
from updateProfile import update_profile
from logout import logout

def screen():
    Con.write("Welcome to LNCT")
    response = input("1. Registration\n2. Login\n3. Exit\nSelect option(1-3): ")
    if response == '1':
        register()
    elif response == '2':
        login.login()
    elif response == '3':
        Con.write("Terminating..")
        exit()
    else:
        return "error"

def logged_in_screen():
    Con.write("Welcome to LNCT, " + sdb.student_db[login.logged_user]["first_name"])
    response = input("1. Profile\n2. Update profile\n3. Logout\n4. Exit\nSelect option(1-4): ")

    if response == '1':
        show_profile()
    elif response == '2':
        update_profile()
    elif response == '3':
        logout()
    elif response == '4':
        Con.write("Terminating..")
        exit()
    else:
        return "error"

def admin_screen():
    Con.write("ADMIN MENU")
    response = input("1. Logout\n2. Exit\nSelect option(1-2): ")

    if response == '1':
        logout()
    elif response == '2':
        Con.write("Terminating..")
        exit()
    else:
        return "error"

def menu():
    while True:
        Con.clear()
        if(login.logged_user == "admin"):
            log = admin_screen()
        elif(login.logged):
            log = logged_in_screen()
        else:
            log = screen()
        if log == "error":
            continue