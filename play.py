import subprocess
import time
import requests
from datetime import datetime

# Tor proxy
proxies = {
    'http': 'socks5h://127.0.0.1:9050',
    'https': 'socks5h://127.0.0.1:9050'
}

# Network interface for tcpdump
INTERFACE = "eth0"  # change if needed

# URLs to fetch
urls = [
    "https://9gag.com"
]

def capture_traffic(url, duration=30):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    pcap_file = f"capture_{timestamp}.pcap"
    
    print(f"[+] Starting packet capture: {pcap_file}")
    
    # Start tcpdump in background
    tcpdump_proc = subprocess.Popen(
        ["sudo", "tcpdump", "-i", INTERFACE, "-s", "0", "-w", pcap_file],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    
    time.sleep(2)  # give tcpdump a moment to start
    
    # Fetch the website via Tor
    try:
        print(f"[+] Fetching {url}")
        response = requests.get(url, proxies=proxies, timeout=duration)
        print(f"[+] Status code: {response.status_code}")
    except Exception as e:
        print("[!] Error fetching site:", e)
    
    # Stop tcpdump
    tcpdump_proc.terminate()
    tcpdump_proc.wait()
    
    print(f"[+] Packet capture saved: {pcap_file}\n")
    return pcap_file

# Run for all URLs
for url in urls:
    capture_traffic(url, duration=25)
