import os
import sys
import time
import subprocess

# Colors for professional terminal look
G = '\033[32m' # Green
R = '\033[31m' # Red
C = '\033[36m' # Cyan
Y = '\033[33m' # Yellow
W = '\033[0m'  # White

def clear():
    os.system('clear')

def banner():
    print(f"""{C}
    ███████╗██╗██████╗ ███████╗██╗  ██╗
    ╚══███╔╝██║██╔══██╗██╔════╝██║ ██╔╝
      ███╔╝ ██║██████╔╝█████╗  █████╔╝ 
     ███╔╝  ██║██╔══██╗██╔══╝  ██╔═██╗ 
    ███████╗██║██║  ██║███████╗██║  ██╗
    ╚══════╝╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
           {R}Framework v1.0 | By: Zirek{W}
    """)

def main_menu():
    while True:
        clear()
        banner()
        print(f"{G}[01]{W} Network Scanner (Nmap Engine)")
        print(f"{G}[02]{W} Web Vulnerability Scan")
        print(f"{G}[03]{W} Port Forwarding (Serveo)")
        print(f"{G}[04]{W} System Security Check")
        print(f"{G}[05]{W} Update & Repair Termux")
        print(f"{R}[00]{W} Exit")
        
        choice = input(f"\n{C}Zirek-Pro > {W}")

        if choice == '01' or choice == '1':
            target = input(f"\n{Y}Enter Target IP/Domain: {W}")
            if target:
                print(f"{G}[*] Scanning {target}...{W}")
                os.system(f"nmap -T4 -A {target}")
                input(f"\n{G}Press Enter to return...{W}")
        
        elif choice == '02' or choice == '2':
            url = input(f"\n{Y}Enter URL (with http/https): {W}")
            if url:
                print(f"{G}[*] Checking headers for {url}...{W}")
                os.system(f"curl -I {url}")
                input(f"\n{G}Press Enter to return...{W}")

        elif choice == '03' or choice == '3':
            port = input(f"\n{Y}Enter Local Port (e.g. 8080): {W}")
            print(f"{G}[*] Opening Tunnel on port {port}...{W}")
            os.system(f"ssh -R 80:localhost:{port} serveo.net")

        elif choice == '04' or choice == '4':
            print(f"\n{C}--- System Health ---{W}")
            os.system("uptime && free -h")
            input(f"\n{G}Press Enter to return...{W}")

        elif choice == '05' or choice == '5':
            print(f"\n{Y}[*] Running System Update...{W}")
            os.system("pkg update && pkg upgrade -y")
            input(f"\n{G}Update Complete. Press Enter...{W}")

        elif choice == '00' or choice == '0':
            print(f"\n{R}Exiting Zirek Framework...{W}")
            break
        else:
            print(f"\n{R}[!] Invalid Option!{W}")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()

