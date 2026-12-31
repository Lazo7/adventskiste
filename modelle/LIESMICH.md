# 3D-Modelle (seit App 3.16)

Liste: `modelle/modelle.json`. Eine neue Fassung eines Modells ändert weder `index.html` noch `sw.js` und bekommt keine App-Version.

| Feld | Bedeutung |
|---|---|
| `key`, `name` | feste Kennung, Anzeigename unter „Versionen → Modelle“ |
| `v` | eigene Nummer; **bei jeder Änderung an einer Datei erhöhen** |
| `base` | Ordner des Modells |
| `files` | Dateien, die sofort für offline gespeichert werden (relativ zu `base`) |
| `lazy` | große Dateien, die erst beim Ansehen geladen werden |
| `scripts`, `ton` | nur Schneemann: Bauplan und Darstellung, Ordner der Tonspuren |
| `ar`, `glb` | Datei für Apple AR Quick Look (USDZ) und für Android (GLB, Scene Viewer) |
| `bin` | nur Haus: Fassung für die 3D-Ansicht der App, Steine nach Stockwerk |

Vorhanden: `schneemann/` (2.1), `haus/` (2.1.1). Das Haus entsteht mit `tools/haus/haus_bauen.py` aus der Studio-Datei von Rebrickable (liegt nicht im Repo); Regeln für Apple AR stehen oben im Skript. **Danach immer auch** `tools/haus/haus_app.py` (3D-Ansicht und Android), sonst zeigen App und AR verschiedene Häuser. `tools/haus/lage.py` prüft vorher, ob Teile in anderen stecken (falscher Nullpunkt). Der Bauplan des Schneemanns entsteht mit `tools/schneemann/bau.py modelle/schneemann/schneemann_modell.js klein`, danach im Hauptordner `tools/schneemann/innen.py` (merkt sich verdeckte Steine und Noppen, die nach dem Aufbau nicht gezeichnet werden). Zum Schluss `tools/schneemann/ar.py` (USDZ und GLB mit Bewegung). Eine neue Fassung des Schneemanns wirkt beim nächsten Öffnen der App.
Ein **neues** Modell (nicht eine neue Fassung) braucht einmal eine Stelle in der App, an der es gezeigt wird.
