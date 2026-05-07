import os import platform print("==============================") 
print(" Welcome to My First Tool ") 
print("==============================") print(f"OS: 
{platform.system()}") print(f"Node Name: {platform.node()}") 
print(f"Release: {platform.release()}") print(f"User: {os.getlogin() if 
hasattr(os, 'getlogin') else 'Termux User'}") 
print("==============================") print("1. Update System") 
print("2. Show My Files") print("3. Exit") choice = input("Choose an 
option: ") if choice == "1":
    os.system("pkg update && pkg upgrade") elif choice == "2": 
    os.system("ls")
elif choice == "3": print("Goodbye!") else: print("Invalid choice.")


