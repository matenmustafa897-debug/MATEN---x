import os
import sys
import time
from pyfiglet import Figlet
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Colors
G = Fore.GREEN
R = Fore.RED
C = Fore.CYAN
Y = Fore.YELLOW
B = Fore.BLUE
W = Fore.WHITE
M = Fore.MAGENTA

def clear():
    os.system('clear')

def startup_animation():
    clear()
    # دروستکردنی ئەنیمەیشنێکی خێرا بۆ کردنەوە
    words = ["LOADING SYSTEM...", "INITIALIZING CORE...", "BYPASSING FIREWALL...", "ACCESS GRANTED!"]
    for word in words:
        print(f"{Y}[*] {word}")
        time.sleep(0.4)
    clear()

def professional_banner():
    # دروستکردنی لۆگۆیەکی گەورە و ستایلۆک
    f = Figlet(font='slant')
    logo = f.renderText('ZIREK')
    
    print(f"{C}{'='*50}")
    print(f"{G}{logo}")
    print(f"{C}{'='*50}")
    print(f"{M}  [+] Framework Name : {W}MatemAdvanced Engine")
    print(f"{M}  [+] Version        : {W}4.0.0 (Premium Build)")
    print(f"{M}  [+] Developer      : {W}Maten II")
    print(f"{M}  [+] Status         : {G}ONLINE / ENCRYPTED")
    print(f"{C}{'='*50}\n")

def menu_design():
    # دیزاینی مێنۆکە بە شێوەی خشتەیەکی جوان
    print(f"{Y}  ╔════════════════════════════════════════╗")
    print(f"{Y}  ║ {W}[01]{G} Web Vulnerability Scan            {Y}║")
    print(f"{Y}  ║ {W}[02]{G} Admin Panel Finder                {Y}║")
    print(f"{Y}  ║ {W}[03]{G} Network Port Scanner              {Y}║")
    print(f"{Y}  ║ {W}[04]{G} Subdomain Discovery               {Y}║")
    print(f"{Y}  ║ {W}[00]{R} Emergency Exit                     {Y}║")
    print(f"{Y}  ╚════════════════════════════════════════╝")

# تاقیکردنەوە
if __name__ == "__main__":
    startup_animation()
    professional_banner()
    menu_design()
    print(f"\n{C}Zirek-OS {R}# {W}", end="")
    input()
    
    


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
    # ئەگەر بەکارهێنەر فەرمانی لەگەڵ ناوی فایلەکە نووسیبوو
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        
        if arg in ['-h', '--help']:
            usage()
            
        # --- لێرەدا کۆدە نوێیەکە دابنێ ---
        elif arg in ['-S', '--super-scan']:
            if len(sys.argv) > 2:
                target = sys.argv[2]
                banner()
                print(f"{Y}[!] WARNING: Starting Super Scan on {target}{W}")
                print(f"{C}[*] This will take some time. Scanning all 65535 ports...{W}")
                os.system(f"nmap -p- -A -T4 {target}")
                print(f"\n{G}[+] Super Scan Completed for {target}{W}")
            else:
                print(f"{R}[!] Error: Please provide a URL or IP for Super Scan.{W}")
        # --------------------------------
        
        elif arg in ['-s', '--scan']:
            # ئەو کۆدانەی پێشتر بۆ سکانی ئاسایی داماننابوو...
            pass
            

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

