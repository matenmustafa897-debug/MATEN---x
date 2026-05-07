import os

def menu():
    print("--- MATEN-X TOOL MENU ---")
    print("1. Run ESH Tool")
    print("2. Run Update")
    print("3. Run Dirs")
    print("4. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == '1':
        os.system('python esh.py')
    elif choice == '2':
        os.system('python update.py')
    elif choice == '3':
        os.system('python dirs.py')
    else:
        print("Exiting...")

if __name__ == "__main__":
    menu()
