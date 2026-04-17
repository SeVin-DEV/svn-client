import sys
import requests
import time
import os

# --- CONFIGURATION ---
# Pointing to your Alibaba Cloud ECS Instance
REMOTE_IP = "47.254.50.97"
PORT = "8080"
URL = f"http://{REMOTE_IP}:{PORT}/chat"

# UI Styling
GREEN = "\033[38;5;82m"
BLUE = "\033[38;5;75m"
RED = "\033[38;5;196m"
RESET = "\033[0m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_screen()
    print(f"{GREEN}--- KAYDEN CORE INTERFACE v4.8 ---{RESET}")
    print(f"{BLUE}[SYSTEM]{RESET} Node Linked: {REMOTE_IP}:{PORT}")
    print(f"{BLUE}[SYSTEM]{RESET} Architecture: SeVin-DEV/svn")
    print("-" * 40)

    while True:
        try:
            # Signal Input
            q = input(f"\n{GREEN}SIGNAL > {RESET}")
            
            if q.lower() in ['exit', 'quit', 'break']:
                print(f"{BLUE}[SYSTEM]{RESET} Terminating link...")
                break
            
            if not q.strip():
                continue

            # Transmission
            print(f"{BLUE}[TRANS TRANSMITTING...]{RESET}", end="\r")
            
            # 60s timeout for complex 'EXEC:' maintenance tasks on the server
            response = requests.get(URL, params={"q": q}, timeout=60)
            
            # Response Handling
            if response.status_code == 200:
                print(f"\n{GREEN}KAYDEN:{RESET} {response.text}")
            else:
                print(f"\n{RED}[!] SIGNAL_FLAKY:{RESET} HTTP {response.status_code}")
                print(f"Server Error: {response.text}")

        except requests.exceptions.ConnectionError:
            print(f"\n{RED}[!] ERR_CONNECTION_REFUSED:{RESET} Engine at {REMOTE_IP} is unreachable.")
            print("Check: Is the security group port 8080 open? Is kayden.sh running?")
        except KeyboardInterrupt:
            print(f"\n{BLUE}[SYSTEM]{RESET} Interface paused.")
            break
        except Exception as e:
            print(f"\n{RED}[ERROR]:{RESET} {str(e)}")

if __name__ == "__main__":
    main()
