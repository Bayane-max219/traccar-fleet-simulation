"""
GPS Fleet Simulator — Antananarivo
===================================
Mampandeha fiara virtuelle 1 na be mba hisehoana amin'ny Traccar Map.
Protocole: OsmAnd (HTTP) — Port 5055

Fampiasana:
  python simulate_gps.py              -> fiara 1
  python simulate_gps.py --count 5   -> fiara 5 miaraka
  python simulate_gps.py --help       -> fanazavana rehetra
"""

import socket
import time
import random
import math
import argparse
import threading
import sys

# ─── Configuration ────────────────────────────────────────────
SERVER_HOST = 'localhost'
SERVER_PORT = 5055

# Toerana manomboka (Antananarivo Analakely)
BASE_LAT = -18.9166
BASE_LON =  47.5167

# Anarana sy ID ny fiara (mitovy amin'ny production)
VEHICLES = [
    {"id": "SINGCOL-CAM01", "name": "Camion Singcol | Ivato"},
    {"id": "SINGCOL-CAM02", "name": "Camion Singcol | Tana Centre"},
    {"id": "BAYANE-PKP01",  "name": "Pick-up Bayane | Andrainarivo"},
    {"id": "BAYANE-PKP02",  "name": "Pick-up Bayane | Ambohimanarina"},
    {"id": "SINGCOL-MOT01", "name": "Moto Livreur | Analakely"},
]

# ─── Fandeferana position iray ───────────────────────────────
def send_position(device_id, lat, lon, speed, bearing):
    """Mandefa position GPS any amin'ny Traccar server (HTTP GET — OsmAnd protocol)."""
    import urllib.request
    ts = int(time.time())
    url = (
        f"http://{SERVER_HOST}:{SERVER_PORT}/?"
        f"id={device_id}"
        f"&timestamp={ts}"
        f"&lat={lat:.6f}"
        f"&lon={lon:.6f}"
        f"&speed={speed:.1f}"
        f"&bearing={bearing:.1f}"
        f"&altitude=1280"
        f"&accuracy=5"
    )
    try:
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'OsmAnd/3.9')
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status == 200
    except Exception as e:
        return False

# ─── Simulation fiara iray ───────────────────────────────────
def simulate_vehicle(vehicle, interval=3, verbose=True):
    """Mampandeha fiara iray mivezivezy."""
    dev_id = vehicle["id"]
    name   = vehicle["name"]

    # Manomboka amin'ny toerana hafa kely (mba tsy mifanindra)
    lat = BASE_LAT + random.uniform(-0.02, 0.02)
    lon = BASE_LON + random.uniform(-0.02, 0.02)
    angle = random.uniform(0, 360)
    step  = 0

    if verbose:
        print(f"  Manomboka: {name} ({dev_id})")

    while True:
        # Manova direction tsindraindray
        if step % 12 == 0:
            angle = random.uniform(0, 360)

        # Mandeha ~40km/h eo ho eo
        dist  = random.uniform(0.0005, 0.0015)
        lat  += math.sin(math.radians(angle)) * dist
        lon  += math.cos(math.radians(angle)) * dist
        speed = random.uniform(15, 65)

        ok = send_position(dev_id, lat, lon, speed, angle)

        if verbose:
            status = "OK " if ok else "ERR"
            print(f"  [{status}] {name:28s} | {lat:.4f},{lon:.4f} | {speed:.0f}km/h | step:{step:04d}")

        step += 1
        time.sleep(interval)

# ─── Main ────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="GPS Fleet Simulator — Antananarivo"
    )
    parser.add_argument(
        "--count", type=int, default=1,
        help="Isa ny fiara ho simulated (1-5, default=1)"
    )
    parser.add_argument(
        "--interval", type=int, default=3,
        help="Segondra isaky ny position (default=3)"
    )
    parser.add_argument(
        "--quiet", action="store_true",
        help="Tsy mampiseho output be be"
    )
    args = parser.parse_args()

    count    = min(max(args.count, 1), 5)
    interval = max(args.interval, 1)
    verbose  = not args.quiet

    print("=" * 55)
    print("  GPS FLEET SIMULATOR — Antananarivo")
    print("=" * 55)
    print(f"  Server  : {SERVER_HOST}:{SERVER_PORT}")
    print(f"  Fiara   : {count}")
    print(f"  Interval: {interval}s")
    print(f"  Base    : {BASE_LAT}, {BASE_LON} (Analakely)")
    print("=" * 55)
    print()
    print("  Jereo ny Map: http://localhost:8082")
    print("  Login: admin / admin")
    print()

    # Raha fiara 1 fotsiny — tsotra
    if count == 1:
        print("  Mandefa position...")
        try:
            simulate_vehicle(VEHICLES[0], interval, verbose)
        except KeyboardInterrupt:
            print("\n  Nijanona. Ctrl+C tapaka.")
        return

    # Fiara be — thread tsirairay
    print(f"  Mampandeha threads {count} miaraka...")
    threads = []
    for i in range(count):
        t = threading.Thread(
            target=simulate_vehicle,
            args=(VEHICLES[i], interval, verbose),
            daemon=True
        )
        threads.append(t)
        t.start()
        time.sleep(0.5)  # offset kely

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n  Nijanona. Ctrl+C tapaka.")

if __name__ == "__main__":
    main()
