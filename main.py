#import os
#print("Current working directory:", os.getcwd())
from SL import *
from Quiz import *

def main():
    print("Welcome to the Python Quiz Game")
    print("1. Sign Up")
    print("2. Login")

    choice = input("Enter your choice (1 or 2): ")

    username = input("Enter username: ")
    password = input("Enter password: ")

    if choice == '1':
        a = SignUp(username, password)
        if a == True:
            print("Sign-up successful! You can now login.")

        if a == False:
            print("Username already used. Please try again")
    
    elif choice == '2':
        success = Login(username, password)
        if success:
            print("Login successful!")
            # Starts the quiz and displays graph
            threading.Thread(target=lambda: call(username)).start()

        else:
            print("Login failed. Please check credentials.")

    else:
        print("Invalid choice. Please restart the program.")

if __name__ == "__main__":
    main()
