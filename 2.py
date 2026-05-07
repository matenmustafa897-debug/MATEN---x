#!/usr/bin/env python3
import os
import sys

# Colors
G = '\033[32m' # Green
R = '\033[31m' # Red
C = '\033[36m' # Cyan
W = '\033[0m'  # White

def banner():
    print(f"{C}====================================")
    print(f"{G}      ZIREK ADVANCED ENGINE        ")
    print(f"{C}===================================={W}")

def main():
    # ئەگەر تەنها بنووسێت zirek ڕێنمایی پیشان بدات
    if len(sys.argv) < 2:
        banner()
        print(f"{G}Usage:{W} zirek [option] <target>")
        print(f"\n{G}Options:{W}")
        print(f"  -s    Fast Port Scan")
        print(f"  -S    Super Intensive Scan")
        print(f"  -h    Show Help")
        sys.exit()

    arg = sys.argv[1]

    if arg == "-h":
        banner()
        print(f"Example: zirek -s google.com")
    
    elif arg == "-s":
        if len(sys.argv) < 3:
            print(f"{R}[!] Error: Target missing. Example: zirek -s google.com{W}")
        else:
            target = sys.argv[2]
            banner()
            print(f"{G}[*] Running Fast Scan on {target}...{W}")
            os.system(f"nmap -F {target}")

    elif arg == "-S":
        if len(sys.argv) < 3:
            print(f"{R}[!] Error: Target missing. Example: zirek -S google.com{W}")
        else:
            target = sys.argv[2]
            banner()
            print(f"{R}[!] Running Super Scan on {target}...{W}")
            os.system(f"nmap -p- -A -T4 {target}")

    else:
        print(f"{R}[!] Unknown command: {arg}{W}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{R}[!] Aborted.{W}")

