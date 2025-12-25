import socket
from datetime import datetime

# 1. Setup the Target
target = input("Enter the IP address or Hostname to scan: ")
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("\n[!] Hostname could not be resolved. Exiting.")
    exit()

print("-" * 50)
print(f"Scanning Target: {target_ip}")
print(f"Time Started: {datetime.now()}")
print("-" * 50)

# 2. The Scanning Loop
try:
    for port in range(1, 1025):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)
        
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"[+] Port {port}: OPEN")
            
            # --- IMPROVED BANNER GRABBING ---
            try:
                # Some services need a 'nudge' to respond. 
                # Sending a generic newline can often trigger a banner.
                s.send(b'Hello\r\n') 
                banner = s.recv(1024).decode().strip()
                if banner:
                    print(f"    |_ Service Info: {banner}")
            except:
                # If no banner is returned, we just move on
                pass
            # ---------------------------------
            
        s.close()

except KeyboardInterrupt:
    print("\n[!] Scan stopped by user.")
except socket.error as e:
    print(f"\n[!] Socket error: {e}")

print("-" * 50)
print("Scanning Completed.")