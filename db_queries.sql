-- ============================================================
-- GPS Database Queries — Ilaina amin'ny asa isan'andro
-- Fampiasana: docker exec -it gps-database mysql -u traccar -ptraccar traccar
-- ============================================================

-- ─── JERENA NY TABLES REHETRA ────────────────────────────────
SHOW TABLES;

-- ─── DEVICES (Fiara rehetra) ─────────────────────────────────
-- Lisitr'ny fiara rehetra ao amin'ny système
SELECT
    id,
    name,
    uniqueid          AS device_id,
    lastupdate        AS farany_nampiasa,
    status
FROM tc_devices
ORDER BY name;

-- ─── POSITIONS (Iza no mandefa data izao?) ───────────────────
-- Positions farany nandraisan'ny server (mampiseho raha mandeha GPS)
SELECT
    d.name            AS fiara,
    p.latitude        AS lat,
    p.longitude       AS lon,
    p.speed           AS hafaingana_kmh,
    p.devicetime      AS fotoana_gps,
    p.servertime      AS fotoana_nandraisan_server
FROM tc_positions p
JOIN tc_devices d ON d.id = p.deviceid
ORDER BY p.servertime DESC
LIMIT 20;

-- ─── FIRY NY POSITIONS AO AMIN'NY DATABASE? ──────────────────
SELECT
    d.name                     AS fiara,
    COUNT(p.id)                AS isan_ny_positions,
    MAX(p.devicetime)          AS farany_nahitana
FROM tc_positions p
JOIN tc_devices d ON d.id = p.deviceid
GROUP BY d.name
ORDER BY isan_ny_positions DESC;

-- ─── DEVICE TSY MANDEFA DATA NANDRITRA NY 1 ORA ──────────────
-- (GPS tsy mifandray — mety simba na tapaka ny connexion)
SELECT
    name,
    uniqueid,
    lastupdate
FROM tc_devices
WHERE lastupdate < NOW() - INTERVAL 1 HOUR
   OR lastupdate IS NULL
ORDER BY lastupdate;

-- ─── HISTORY NY FIARA IRAY (Soloina MIGUEL001) ───────────────
SELECT
    latitude, longitude, speed, bearing, devicetime
FROM tc_positions
WHERE deviceid = (
    SELECT id FROM tc_devices WHERE uniqueid = 'MIGUEL001'
)
ORDER BY devicetime DESC
LIMIT 50;

-- ─── FAFANA POSITIONS TALOHA (6 volana lasa) ─────────────────
-- ATAOVY BACKUP ALOHA! Avy eo fotsiny no mamerina ity:
-- DELETE FROM tc_positions
-- WHERE devicetime < NOW() - INTERVAL 6 MONTH;

-- ─── STATS ANKAPOBENY ────────────────────────────────────────
SELECT
    (SELECT COUNT(*) FROM tc_devices)   AS fiara_rehetra,
    (SELECT COUNT(*) FROM tc_positions) AS positions_rehetra,
    (SELECT COUNT(*) FROM tc_users)     AS mpampiasa_rehetra,
    (SELECT COUNT(*) FROM tc_events)    AS events_rehetra;
