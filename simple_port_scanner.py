import socket
import sys

# Target URL user se lo
if len(sys.argv) != 2:
    print("Upyog: python3 simple_port_scanner.py <Target_IP_or_Domain>")
    print("Example: python3 simple_port_scanner.py httpbin.org")
    sys.exit(1)

target = sys.argv[1]

# Scanning ke liye ports ki list
# Web (80, 443), Remote Login (22, 23, 3389), File Transfer (21)
ports_to_check = [21, 22, 23, 80, 443, 8080, 3389] 

print(f"\n--- Port Scanning Started on {target} ---\n")

for port in ports_to_check:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5) # Tej scan ke liye time kam kiya
        
        result = sock.connect_ex((target, port)) 
        
        if result == 0:
            print(f"[OPEN] Port {port}: Khula Hua Hai")
        
        sock.close() 
        
    except socket.gaierror:
        print("ERROR: Hostname could not be resolved.")
        sys.exit(1)
    except socket.error:
        # Chhote time-out ke karan yeh error aa sakta hai, isse ignore karo
        pass 

# चलाने का तरीका: python3 simple_port_scanner.py httpbin.org
