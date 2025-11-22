import time, os
def clear():
    os.system("clear")

def write(string):
    for char in string:
        print(char, end="", flush=True)
        time.sleep(0.015)
    print()