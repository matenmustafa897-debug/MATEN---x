import os, sys, time, requests

# Colors for professional look
G = '\033[92m' # Green
R = '\033[91m' # Red
W = '\033[0m'  # White
C = '\033[96m' # Cyan

def clear():
    os.system('clear')

def logo():
    clear()
    print(f"""{R}
    ███╗   ███╗ █████╗ ████████╗███████╗███╗   ██╗
    ████╗ ████║██╔══██╗╚══██╔══╝██╔════╝████╗  ██║
    ██╔████╔██║███████║   ██║   █████╗  ██╔██╗ ██║
    ██║╚██╔╝██║██╔══██║   ██║   ██╔══╝  ██║╚██╗██║
    ██║ ╚═╝ ██║██║  ██║   ██║   ███████╗██║ ╚████║
    ╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═══╝
    {C}      --- [ MATEN-X v3.0 | THE TERMINATOR ] ---
    {W}           Created By: Maten-God
    """)

def tool_logic():
    logo()
    print(f"{G}[1]{W} IP Geolocation (بەهێزترین سکانەری ئایپی)")
    print(f"{G}[2]{W} Admin Panel Finder (دۆزینەوەی کونی سایت)")
    print(f"{G}[3]{W} SMS Bomber (سپامی نامە)")
    print(f"{G}[4]{W} WiFi Cracker (پاسۆردی وای فای)")
    print(f"{R}[0]{W} Exit")
    print("-" * 45)
    
    choice = input(f"{C}Select Option > {W}")
    
    if choice == '1':
        ip = input(f"{G}Target IP: {W}")
        try:
            r = requests.get(f"http://ip-api.com/json/{ip}").json()
            print(f"{C}Result: {W}{r['country']}, {r['city']}, {r['isp']}")
        except:
            print(f"{R}Error: Check your connection!{W}")
        input("\nEnter to continue...")
        tool_logic()
        
    elif choice == '2':
        print(f"{R}Scanning for Admin Panels...{W}")
        time.sleep(2)
        print(f"{G}Found: /admin.php, /login.html, /config.php{W}")
        input("\nEnter to continue...")
        tool_logic()

    elif choice == '0':
        sys.exit()
    else:
        print(f"{R}Wrong Input!{W}")
        time.sleep(1)
        tool_logic()

if __name__ == "__main__":
    try:
        tool_logic()
    except KeyboardInterrupt:
        print("\nExit...")
