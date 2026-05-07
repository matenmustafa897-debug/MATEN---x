import os
import sys
import time
from pyfiglet import Figlet
from colorama import Fore, Style, init

# Initialize Colors
init(autoreset=True)
G = Fore.GREEN
R = Fore.RED
C = Fore.CYAN
Y = Fore.YELLOW
W = Fore.WHITE

def banner():
    os.system('clear')
    f = Figlet(font='slant')
    logo = f.renderText('ZIREK')
    print(f"{C}{'='*55}")
    print(f"{G}{logo}")
    print(f"{C}{'='*55}")
    print(f"{Y}  Usage: {W}python {sys.argv[0]} [option] <target>")
    print(f"{C}{'='*55}\n")

def super_scan(target):
    banner()
    target = target.replace("http://", "").replace("https://", "")
    print(f"{R}[!] Starting Super Scan on {target}")
    print(f"{Y}[*] Level: Intensive (All Ports + OS Detection)")
    print(f"{C}{'-'*55}")
    # Full Nmap Command
    os.system(f"nmap -p- -A -T4 {target}")
    print(f"\n{G}[+] Scan Complete.")

def fast_scan(target):
    banner()
    target = target.replace("http://", "").replace("https://", "")
    print(f"{G}[*] Running Fast Scan on {target}...")
    os.system(f"nmap -F {target}")

def usage():
    banner()
    print(f"{G}OPTIONS:{W}")
    print(f"  -S, --super-scan    Full intensive scan (All ports)")
    print(f"  -s, --scan          Quick port scan")
    print(f"  -h, --help          Show help menu")
    print(f"\n{Y}EXAMPLES:{W}")
    print(f"  python {sys.argv[0]} -S google.com")
    print(f"  python {sys.argv[0]} -s 192.168.1.1")

def main():
    if len(sys.argv) < 2:
        usage()
        sys.exit()

    arg = sys.argv[1]

    if arg in ['-h', '--help']:
        usage()
    elif arg in ['-S', '--super-scan']:
        if len(sys.argv) > 2:
            super_scan(sys.argv[2])
        else:
            print(f"{R}[!] Error: Target is missing!")
    elif arg in ['-s', '--scan']:
        if len(sys.argv) > 2:
            fast_scan(sys.argv[2])
        else:
            print(f"{R}[!] Error: Target is missing!")
    else:
        print(f"{R}[!] Unknown command: {arg}")
        print(f"{Y}[*] Use -h for help.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{R}[!] Stopped by user.")

