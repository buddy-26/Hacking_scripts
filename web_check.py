import requests 

target_url = "http://httpbin.org"

print(f"\n--- Checking Headers for {target_url} ---")

try:
    # Website ko request bhejo
    response = requests.get(target_url)

    # Status code check karo
    if response.status_code == 200:
        print("Status: SUCCESS (200 OK)")
    else:
        print(f"Status: FAILED ({response.status_code})")

    # Sabse important headers print karo
    print("\n--- Important Headers ---")
    
    # 1. Server software ki jaanch
    server_info = response.headers.get('Server', 'Not disclosed')
    print(f"1. Server Software: {server_info}") 
    
    # 2. Security ki janch (X-Frame-Options)
    security_check = response.headers.get('X-Frame-Options', 'MISSING')
    print(f"2. X-Frame-Options: {security_check}")
    
    # 3. Content Type
    content_type = response.headers.get('Content-Type')
    print(f"3. Content Type: {content_type}")

except requests.exceptions.RequestException as e:
    print(f"ERROR: Request failed. Check your internet connection or URL. \n{e}")


