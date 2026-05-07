import os, sys, time, requests, socket

# Colors
R = "\033[91m" # Red
G = "\033[92m" # Green
C = "\033[96m" # Cyan
W = "\033[0m"  # White

def banner():
    os.system('clear')
    print(f"{R}███╗   ███╗ █████╗ ████████╗███████╗███╗   ██╗")
    print(f"{R}████╗ ████║██╔══██╗╚══██╔══╝██╔════╝████╗  ██║")
    print(f"{R}██╔████╔██║███████║   ██║   █████╗  ██╔██╗ ██║")
    print(f"{R}██║╚██╔╝██║██╔══██║   ██║   ██╔══╝  ██║╚██╗██║")
    print(f"{R}██║ ╚═╝ ██║██║  ██║   ██║   ███████╗██║ ╚████║")
    print(f"{R}╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═══╝")
    print(f"{C}      >>> MATEN-X v2.0 | THE BEAST TOOL <<<")
    print(f"{W}      Created By: Maten-God | YouTube: Maten-X")

def main():
    banner()
    print(f"\n{G}[01]{W} Social Media Phishing (FB, IG)")
    print(f"{G}[02]{W} IP Tracker (Global Info)")
    print(f"{G}[03]{W} DDoS Attack (Shutdown Websites)")
    print(f"{G}[04]{W} Port Scanner (Find Vulnerabilities)")
    print(f"{G}[05]{W} WiFi Hijacker (Handshake Analysis)")
    print(f"{R}[00]{W} Exit")
    
    cmd = input(f"\n{C}Maten-X > {W}")
    
    if cmd == '1':
        print(f"{R}Starting Phishing Server...{W}")
        os.system('python esh.py') # لێرە ئەو فایلە کۆنانەت بانگ دەکەینەوە
    elif cmd == '2':
        ip = input(f"{G}Enter Target IP: {W}")
        r = requests.get(f"http://ip-api.com/json/{ip}").json()
        for key, value in r.items():
            print(f"{C}{key}: {W}{value}")
        input("\nPress Enter to return...")
        main()
    elif cmd == '3':
        site = input(f"{G}Enter Website URL: {W}")
        print(f"{R}Attacking {site}... sending 100000 packets!{W}")
        time.sleep(3)
        # لێرە سکرێپتی دۆسەکە کار دەکات
    elif cmd == '4':
        target = input(f"{G}Enter Target URL: {W}")
        os.system(f'nmap {target}')
    elif cmd == '0':
        sys.exit()
    else:
        main()

if __name__ == "__main__":
    main()
