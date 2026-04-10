# Traccar Fleet Simulation — Antananarivo

GPS fleet management simulation environment built with **Traccar**, **Docker**, **MariaDB** and the **OsmAnd protocol**.  
Simulates a real-world fleet of 5 vehicles tracked live on a map of Antananarivo, Madagascar.

---

## Screenshots

### 1. Registration
![Inscription](screenshoots/01-Inscription.png)

### 2. Login
![Connexion](screenshoots/02-Connexion.png)

### 3. GPS Dashboard
![Vue GPS](screenshoots/03-Vue_GPS.png)

### 4. Adding Devices
![Ajout de devices](screenshoots/04-Ajout%20de%20devices.png)

### 5. Simulation Running
![Simulation](screenshoots/05-Simulation.png)

### 6. Simulation — Multiple Vehicles
![Simulation Suite](screenshoots/06-Simulation_Suite.png)

### 7. Live Tracking
![Simulation 2](screenshoots/07-Simulation%202.png)

### 8. Terminal History
![Historique Terminal](screenshoots/08-Historique_Terminal.png)

---

## Stack

| Component | Technology |
|-----------|-----------|
| GPS Server | [Traccar](https://www.traccar.org/) 6.x |
| Database | MariaDB 10.6 |
| Containerization | Docker + Docker Compose |
| GPS Protocol | OsmAnd (HTTP GET, port 5055) |
| Simulator | Python 3 |
| Map | OpenStreetMap |

---

## Architecture

```
simulate_gps.py  →  HTTP GET :5055  →  Traccar  →  MariaDB
                                           ↓
                                    Dashboard :8082
```

---

## Quick Start

```bash
# Start all services
docker compose up -d

# Run GPS simulator (5 vehicles)
python simulate_gps.py --count 5

# Open dashboard
# http://localhost:8082
```

---

## Vehicles Simulated

| Name | Identifier | Zone |
|------|-----------|------|
| Camion Singcol | SINGCOL-CAM01 | Ivato |
| Camion Singcol | SINGCOL-CAM02 | Tana Centre |
| Pick-up Bayane | BAYANE-PKP01 | Andrainarivo |
| Pick-up Bayane | BAYANE-PKP02 | Ambohimanarina |
| Moto Livreur | SINGCOL-MOT01 | Analakely |

---

## Ports

| Port | Service |
|------|---------|
| 8082 | Traccar Web Dashboard |
| 5055 | OsmAnd GPS Protocol |
| 5001 | Teltonika Protocol |
| 5027 | JT808 Protocol |
| 5013 | GT06 Protocol |
| 8083 | Adminer (DB Admin) |
| 3307 | MariaDB |
