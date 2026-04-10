"""
GPS Project — Status Check
===========================
Manao test ny zavatra rehetra ao amin'ny simulation:
  python check_status.py
"""
import socket
import subprocess
import sys
import time

def check(label, fn):
    try:
        result = fn()
        print(f"  OK   {label}")
        return True
    except Exception as e:
        print(f"  ERR  {label}  [{e}]")
        return False

def tcp_connect(host, port, timeout=3):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    s.connect((host, port))
    s.close()

def send_gps_test():
    ts = int(time.time())
    msg = f"/?id=TEST001&timestamp={ts}&lat=-18.9166&lon=47.5167&speed=30&bearing=45&altitude=1280&accuracy=5\n"
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)
    s.connect(('localhost', 5055))
    s.send(msg.encode())
    s.close()

print()
print("=" * 50)
print("  GPS PROJECT — Status Check")
print("=" * 50)
print()

results = []

# Docker containers
results.append(check("Docker mandeha",
    lambda: subprocess.run(['docker', 'ps'], capture_output=True, check=True)))

results.append(check("Container gps-server mandeha",
    lambda: subprocess.run(['docker', 'inspect', '--format={{.State.Running}}', 'gps-server'],
                           capture_output=True, check=True).stdout.strip() == b'true'))

results.append(check("Container gps-database mandeha",
    lambda: subprocess.run(['docker', 'inspect', '--format={{.State.Running}}', 'gps-database'],
                           capture_output=True, check=True).stdout.strip() == b'true'))

results.append(check("Container gps-adminer mandeha",
    lambda: subprocess.run(['docker', 'inspect', '--format={{.State.Running}}', 'gps-adminer'],
                           capture_output=True, check=True).stdout.strip() == b'true'))

# Network ports
results.append(check("Port 8082 (Traccar Dashboard)",
    lambda: tcp_connect('localhost', 8082)))

results.append(check("Port 5055 (OsmAnd GPS Protocol)",
    lambda: tcp_connect('localhost', 5055)))

results.append(check("Port 5001 (Teltonika Protocol)",
    lambda: tcp_connect('localhost', 5001)))

results.append(check("Port 8083 (Adminer Database UI)",
    lambda: tcp_connect('localhost', 8083)))

# GPS data sending
results.append(check("GPS data mandefa ho amin'ny server",
    send_gps_test))

# Summary
ok    = sum(results)
total = len(results)
pct   = round(ok / total * 100)

print()
print("=" * 50)
print(f"  SCORE: {ok}/{total} ({pct}%)")
print("=" * 50)

if ok == total:
    print()
    print("  VITA TSARA! Miasa ny rehetra.")
    print()
    print("  Dingana manaraka:")
    print("  1. Sokafy browser: http://localhost:8082")
    print("     Login: admin / admin")
    print("  2. Manampy device: Settings > Devices > Add")
    print("     Unique ID: MIGUEL001")
    print("  3. Mampandeha simulator:")
    print("     python simulate_gps.py --count 1")
    print("  4. Jereo fiara mipetraka amin'ny Map!")
elif ok >= total * 0.7:
    print()
    print("  Ankamaroany mandeha. Jereo ny ERR eo ambony.")
else:
    print()
    print("  Maro ny olana. Jereo:")
    print("  - Docker Desktop misokatra ve?")
    print("  - docker-compose up -d vita ve?")

print()
