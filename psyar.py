#!/usr/bin/env python3
import os
import sys

# ڕەنگەکان
G = '\033[32m'
R = '\033[31m'
W = '\033[0m'

def banner():
    print(f"{G}ZIREK TOOL v1.0{W}")
    print("-" * 20)

def main():
    # ئەگەر تەنها بنووسێت zirek بەبێ هیچی تر، ڕێنمایی پیشان بدات
    if len(sys.argv) < 2:
        banner()
        print(f"Usage: zirek [option] <target>")
        print(f"Options:")
        print(f"  -s  Fast Scan")
        print(f"  -S  Super Scan")
        sys.exit()

    option = sys.argv[1]
    
    # مەرج بۆ جێبەجێکردنی فەرمانی -s
    if option == "-s":
        if len(sys.argv) < 3:
            print(f"{R}Error: Please provide a target URL!{W}")
        else:
            target = sys.argv[2]
            print(f"{G}[*] Fast Scanning {target}...{W}")
            os.system(f"nmap -F {target}")

    # مەرج بۆ جێبەجێکردنی فەرمانی -S
    elif option == "-S":
        if len(sys.argv) < 3:
            print(f"{R}Error: Please provide a target URL!{W}")
        else:
            target = sys.argv[2]
            print(f"{G}[*] Super Scanning {target}...{W}")
            os.system(f"nmap -p- -A -T4 {target}")

    else:
        print(f"{R}Unknown option: {option}{W}")

if __name__ == "__main__":
    main()

