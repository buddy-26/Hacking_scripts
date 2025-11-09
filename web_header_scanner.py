import requests
import sys

# URL user se lo (input se)
if len(sys.argv) != 2:
    print("Upyog: python3 web_header_scanner.py <URL>")
    print("Example: python3 web_header_scanner.py https://example.com")
    sys.exit(1)

target_url = sys.argv[1]

# Agar URL mein http/https nahi hai to jod do
if not target_url.startswith('http'):
    target_url = 'http://' + target_url

print(f"\n--- Scanning Headers for {target_url} ---")

try:
    response = requests.get(target_url, timeout=10) # 10 second ka timeout
    
    print("\n--- Important Headers ---")
    
    # 1. Server software ki jaanch (Jaanne ke liye ki konsa OS hai)
    server_info = response.headers.get('Server', 'Not disclosed')
    print(f"[+] Server Software: {server_info}") 
    
    # 2. X-Frame-Options ki jaanch (Clickjacking security)
    security_check = response.headers.get('X-Frame-Options', 'MISSING')
    print(f"[+] X-Frame-Options: {security_check}")
    
    # 3. Content Type ki jaanch
    content_type = response.headers.get('Content-Type')
    print(f"[+] Content Type: {content_type}")
    
except requests.exceptions.RequestException as e:
    print(f"\n[ERROR] Request failed or Timeout. Check internet/URL.")
    
# चलाने का तरीका: python3 web_header_scanner.py httpbin.org
