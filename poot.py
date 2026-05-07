import os
import sys
import time
import subprocess

# ڕەنگەکان بۆ ستایلی تێرمیناڵ
G = '\033[32m' # سەوز
R = '\033[31m' # سوور
C = '\033[36m' # شین
Y = '\033[33m' # زەرد
W = '\033[0m'  # سپی

def clear():
    os.system('clear')

def logo():
    print(f"""{G}
    __________  __________  ______   ____  ____  ____ 
   /_  __/ __ \/ __ \/ __ \/ ____/  / __ \/ __ \/ __ \\
    / / / / / / / / / / / / / __/   / /_/ / /_/ / / / /
   / / / /_/ / /_/ / /_/ / /___/   / ____/ _, _/ /_/ / 
  /_/  \____/\____/\____/_____/   /_/   /_/ |_|\____/  
               {R}By: Zirek | High-Level Tool{W}
    """)

def run_command(cmd):
    """جێبەجێکردنی فەرمانی سیستەم و نیشاندانی ئەنجامەکەی"""
    print(f"{Y}[*] خەریکی کارکردنە...{W}")
    try:
        result = subprocess.check_output(cmd, shell=True).decode()
        print(f"{G}{result}{W}")
    except Exception as e:
        print(f"{R}[!] هەڵە لە جێبەجێکردن: {e}{W}")

def ip_scanner():
    print(f"\n{C}--- بەشی سکانی نێتۆرک ---{W}")
    target = input(f"{Y}[?] ئایپی یان دۆمەین بنووسە: {W}")
    if target:
        print(f"{G}[+] خەریکی سکانکردنی {target} بە Nmap...{W}")
        # لێرەدا فەرمانێکی بەهێزی وەک nmap بەکاردەهێنین
        os.system(f"nmap -F {target}")
    input(f"\n{G}بۆ گەڕانەوە ئینتەر بکە...{W}")

def port_forward():
    print(f"\n{C}--- بەشی Port Forwarding (Localhost to Web) ---{W}")
    port = input(f"{Y}[?] ئەو پۆرتەی دەتەوێت بیکەیتەوە (نموونە: 8080): {W}")
    print(f"{G}[+] چالاککردنی SSH Tunnel...{W}")
    os.system(f"ssh -R 80:localhost:{port} serveo.net")

def main():
    while True:
        clear()
        logo()
        print(f"{G}[1]{W} Network Scanner (Nmap Engine)")
        print(f"{G}[2]{W} Port Forwarding (Serveo)")
        print(f"{G}[3]{W} System Info & Security Check")
        print(f"{G}[4]{W} Install Essential Hacking Tools")
        print(f"{R}[0]{W} Exit")
        
        cmd = input(f"\n{C}Zirek-Pro > {W}")

        if cmd == '1':
            ip_scanner()
        elif cmd == '2':
            port_forward()
        elif cmd == '3':
            run_command("uname -a && uptime")
            input("بۆ گەڕانەوە ئینتەر بکە...")
        elif cmd == '4':
            print(f"{Y}[*] خەریکی دامەزراندنی تووڵە سەرەکییەکانە...{W}")
            os.system("pkg install nmap git python php curl -y")
            input("تەواو بوو! ئینتەر بکە...")
        elif cmd == '0':
            print(f"{G}ماڵئاوا!{W}")
            break
        else:
            print(f"{R}[!] بژاردەی هەڵە!{W}")
            time.sleep(1)

if __name__ == "__main__":
    main()

