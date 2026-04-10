#!/usr/bin/env bash
# ============================================================
# GPS Project — Baiko matetika ampiasaina
# Sokafy ity file ity ho reference amin'ny Terminal
# ============================================================

# ─── START / STOP ────────────────────────────────────────────
alias gps-start='cd /c/gps-project && docker-compose up -d && echo "GPS Server mandeha"'
alias gps-stop='cd /c/gps-project && docker-compose stop && echo "GPS Server nijanona"'
alias gps-restart='cd /c/gps-project && docker-compose restart && echo "Restarted"'
alias gps-status='docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"'

# ─── LOGS ────────────────────────────────────────────────────
alias gps-logs='docker logs gps-server --tail 50'
alias gps-logs-live='docker logs gps-server -f'
alias gps-db-logs='docker logs gps-database --tail 20'

# ─── ENTRER DANS LES CONTAINERS ──────────────────────────────
alias gps-shell='docker exec -it gps-server bash'
alias db-shell='docker exec -it gps-database bash'

# ─── DATABASE ────────────────────────────────────────────────
alias db-connect='docker exec -it gps-database mysql -u traccar -ptraccar traccar'

# ─── BACKUP ──────────────────────────────────────────────────
alias gps-backup='docker exec gps-database mysqldump -u traccar -ptraccar traccar > /c/gps-project/backup_GPS_$(date +%Y%m%d_%H%M%S).sql && echo "Backup vita"'

# ─── SIMULATOR ───────────────────────────────────────────────
alias gps-sim1='cd /c/gps-project && python simulate_gps.py --count 1'
alias gps-sim5='cd /c/gps-project && python simulate_gps.py --count 5'

# ─── STATS ───────────────────────────────────────────────────
alias gps-stats='docker stats gps-server gps-database --no-stream'
alias gps-resources='docker stats --no-stream'

echo "GPS aliases loaded. Commands available:"
echo "  gps-start    -> Mampandeha containers"
echo "  gps-stop     -> Mijanona containers"
echo "  gps-status   -> Jerena status"
echo "  gps-logs     -> Mamaky logs"
echo "  gps-shell    -> SSH ao amin'ny server"
echo "  db-connect   -> Miditra MariaDB"
echo "  gps-backup   -> Manao backup"
echo "  gps-sim1     -> Mampandeha simulator fiara 1"
echo "  gps-sim5     -> Mampandeha simulator fiara 5"
echo "  gps-stats    -> Jerena RAM/CPU"
