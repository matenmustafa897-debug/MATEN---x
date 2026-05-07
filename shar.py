import os
import sys
import time
import requests

# Colors
G = '\033[32m' # Green
R = '\033[31m' # Red
C = '\033[36m' # Cyan
Y = '\033[33m' # Yellow
W = '\033[0m'  # White

def banner():
    print(f"""{C}
    ███████╗██╗██████╗ ███████╗██╗  ██╗
    ╚══███╔╝██║██╔══██╗██╔════╝██║ ██╔╝
      ███╔╝ ██║██████╔╝█████╗  █████╔╝ 
     ███╔╝  ██║██╔══██╗██╔══╝  ██╔═██╗ 
    ███████╗██║██║  ██║███████╗██║  ██╗
    ╚══════╝╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
           {R}CLI Engine Active | v3.0{W}
    """)

def scan_website(target):
    target = target.replace("http://", "").replace("https://", "")
    print(f"\n{Y}[!] Starting Fast Scan on: {target}{W}")
    
    # 1. Admin Finder Part
    print(f"{C}[*] Checking Admin Panels...{W}")
    paths = ['/admin', '/login', '/wp-admin', '/cp']
    for path in paths:
        try:
            res = requests.get(f"http://{target}{path}", timeout=2)
            if res.status_code == 200:
                print(f"{G}[+] Found Admin Path: {path}{W}")
        except: pass

    # 2. Port Scan (using system nmap)
    print(f"{C}[*] Scanning Open Ports...{W}")
    os.system(f"nmap -F {target}")

def usage():
    banner()
    print(f"Usage: python {sys.argv[0]} [options] <target>")
    print(f"\nOptions:")
    print(f"  -s, --scan    Full scan for a website")
    print(f"  -h, --help    Show this help message")
    print(f"\nExample: {G}python zirek.py -s google.com{W}")

def main():
    # Agar user argument-î daxl krd buu (weku -s google.com)
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        
        if arg in ['-h', '--help']:
            usage()
        elif arg in ['-s', '--scan']:
            if len(sys.argv) > 2:
                banner()
                scan_website(sys.argv[2])
            else:
                print(f"{R}[!] Error: Please provide a target website.{W}")
        else:
            print(f"{R}[!] Unknown command. Use -h for help.{W}")
    
    # Agar tanha toolakay krdawa (Interactive Mode)
    else:
        banner()
        print(f"{G}[01]{W} Fast Scan Website")
        print(f"{R}[00]{W} Exit")
        choice = input(f"\n{C}Zirek > {W}")
        if choice == '1':
            target = input("Enter Website: ")
            scan_website(target)

if __name__ == "__main__":
    main()

