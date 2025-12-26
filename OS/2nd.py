import os
def current_path():
    print("curent working directory before")
    print(os.getcwd())
    print()

current_path()
os.chdir('../')
current_path()