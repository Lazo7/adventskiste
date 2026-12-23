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
| `ar` | nur Haus: Datei für Apple AR Quick Look |

Vorhanden: `schneemann/` (1.0), `haus/` (1.0). Eine neue Fassung des Schneemanns wirkt beim nächsten Öffnen der App.
Ein **neues** Modell (nicht eine neue Fassung) braucht einmal eine Stelle in der App, an der es gezeigt wird.
