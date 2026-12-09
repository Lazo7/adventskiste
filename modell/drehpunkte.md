# Liste der Drehpunkte & Gelenke – 3D-Schneemann

Koordinatensystem (LDraw-Standard): `Y = 0` liegt auf der Deckeloberfläche, `-Y` zeigt nach oben, `-Z` nach vorn (Richtung untere Deckelkante / Kinder), `+X` nach rechts aus Betrachtersicht (`1 LDU = 0,4 mm`, `1 Noppe = 20 LDU = 8,0 mm`).

| Baugruppe | Drehpunkt `(X, Y, Z)` LDU | Drehpunkt `(X, Y, Z)` mm (Three.js: +Y oben, +Z vorn) | Achse(n) | Bereich (°) | Wofür | Echtes Gelenkteil |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Schneefläche, Tanne & Bauch** (`base`, `tree`, `belly`) | `(0, 0, 0)` | `(0, 0, 0)` | – (starr) | `0°` | Fester Stand auf dem Deckel | Nein (fest verbaut) |
| **Oberkörper** (`torso`: Brust + Schal) | `(0, -120, 0)` | `(0, +48,0, 0)` | X (Nicken), Z (Neigen) | X: `−6° … +8°`, Z: `−8° … +8°` (kombiniert max. `10°`) | Elastisches Wippen (`full`), Neigen (`unpacked`), Zusammensinken (`empty`) | Nein (sanfte elastische Biegung über 96 LDU Höhe, keine Lücken) |
| **Hals – Drehen / Yaw** (`neck_yaw`) | `(0, -228, 0)` | `(0, +91,2, 0)` | Y (vertikal) | `−32° … +32°` | Freudiges Umschauen (`full`), Kopfschütteln (`empty`) | **Ja:** Drehteller 2×2 (`3680`/`3679`, Weiß, im Schal-Hohlraum versteckt) |
| **Kopf – Nicken / Pitch** (`head`) | `(0, -252, 0)` | `(0, +100,8, 0)` | X (horizontal quer) | `−12° … +18°` | Sprech-Nicken, trauriges Senken & Einschlafen (`empty`) | **Ja:** Scharnierstein 1×2 (`3937`/`3938`, Weiß, im Schal versteckt) |
| **Kohlemund – Klappmaul** (`mouth`, Variante B) | `(0, -292, -46)` | `(0, +116,8, +18,4)` | X (horizontal quer) | `0° … +20°` (nach vorn-unten) | Klappmaul synchron zur Sprach-Lautstärke (geschlossen bündiger Kohlemund) | **Ja:** Stange 3L (`87994`) in 2× Clip-Platte (`4085d`, im Kinn versenkt) |
| **Hut – Salto** (`hat`, `full`) | `(0, -368, 0)` | `(0, +147,2, 0)` | Y-Hub + X-Salto | Hub `0…+64 mm`, Salto `0°…360°` | Jubel-Salto (`full`, Tage 1–23) | Nein (auf Kopfnoppen aufgesteckt) |
| **Hut – Feierliches Lüften** (`hat`, Tag 24) | `(0, -368, +40)` | `(0, +147,2, -16,0)` | X (hintere Krempenkante) | `0° … −28°` | Feierliches Hutlüften an Heiligabend (Tag 24) | Nein (auf Kopfnoppen aufgesteckt) |
| **Arm links (`+X`, Betrachter rechts)** (`arm_L`) | `(+48, -172, 0)` | `(+19,2, +68,8, 0)` | Z (Heben/Senken), Y (Schwenk) | Z: `−30° … +48°`, Y: `−15° … +15°` | Jubeln (`full`), Winken (`unpacked`), Absinken (`empty`) | **Ja:** Kugelgelenk `14417` + Pfanne `14704` (in Schulter versenkt) |
| **Arm rechts (`−X`, Betrachter links)** (`arm_R`) | `(-48, -172, 0)` | `(-19,2, +68,8, 0)` | Z (Heben/Senken), Y (Schwenk) | Z: `−30° … +48°`, Y: `−15° … +15°` | Jubeln (`full`), Absinken (`empty`) | **Ja:** Kugelgelenk `14417` + Pfanne `14704` (in Schulter versenkt) |

## Automatisches Prüfergebnis (`verify_schneemann.py`)
- **Teilezahl:** 348 Steine (Richtwert 200–400)
- **Maße:** Höhe **185,6 mm** (464 LDU ≤ 200 mm), Tannenbäumchen **70,4 mm** (≤ 92,8 mm)
- **Konnektivität / Halt:** **348 / 348** Teile durchgehend mit der Deckel-Basis (`Y = 0`) verbunden (0 schwebende Teile)
- **Grundstellung (OBB-SAT):** **0 Kollisionen**
- **Posen-Prüfung (alle 6 Extrem-Posen):**
  - `full_jubel`: **0 Durchdringungen**
  - `full_links`: **0 Durchdringungen**
  - `empty_schlaf`: **0 Durchdringungen**
  - `empty_schuettel`: **0 Durchdringungen**
  - `unpacked_wink`: **0 Durchdringungen**
  - `tag24_hutlueft`: **0 Durchdringungen**
