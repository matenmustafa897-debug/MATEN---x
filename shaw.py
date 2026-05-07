import os
import sys

# ڕەنگەکان بە شێوەی سادە بۆ ئەوەی پێویستت بە هیچ Module ک نەبێت
G = '\033[32m' # سەوز
R = '\033[31m' # سوور
Y = '\033[33m' # زەرد
C = '\033[36m' # شین
W = '\033[0m'  # سپی

def banner():
    # دروستکردنی لۆگۆ بەبێ pyfiglet بۆ ئەوەی هەڵە نەدات
    print(f"""{C}
    ███████╗██╗██████╗ ███████╗██╗  ██╗
    ╚══███╔╝██║██╔══██╗██╔════╝██║ ██╔╝
      ███╔╝ ██║██████╔╝█████╗  █████╔╝ 
     ███╔╝  ██║██╔══██╗██╔══╝  ██╔═██╗ 
    ███████╗██║██║  ██║███████╗██║  ██╗
    ╚══════╝╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
    {W}""")

def main():
    # پشکنینی ئەوەی ئایا بەکارهێنەر ئارگیومێنتی نووسیوە یان نا
    if len(sys.argv) < 2:
        banner()
        print(f"{Y}Usage:{W} python {sys.argv[0]} [option] <target>")
        print(f"\n{G}Options:{W}")
        print(f"  -s    Fast Port Scan")
        print(f"  -S    Super Intensive Scan")
        print(f"\n{Y}Example:{W}")
        print(f"  python {sys.argv[0]} -s google.com")
        return

    option = sys.argv[1]

    # پشکنینی فەرمانی -s
    if option == "-s":
        if len(sys.argv) < 3:
            print(f"{R}[!] Error: Please provide a target URL.{W}")
        else:
            target = sys.argv[2]
            banner()
            print(f"{G}[*] Target: {target}")
            print(f"[*] Running Fast Scan...{W}\n")
            os.system(f"nmap -F {target}")

    # پشکنینی فەرمانی -S
    elif option == "-S":
        if len(sys.argv) < 3:
            print(f"{R}[!] Error: Please provide a target URL.{W}")
        else:
            target = sys.argv[2]
            banner()
            print(f"{R}[!] Target: {target}")
            print(f"[!] Running Intensive Super Scan...{W}\n")
            os.system(f"nmap -p- -A -T4 {target}")

    else:
        print(f"{R}[!] Unknown option: {option}{W}")
        print(f"{Y}[*] Use -s or -S as options.{W}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{R}[!] Aborted by user.{W}")

