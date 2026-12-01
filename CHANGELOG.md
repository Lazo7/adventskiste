# Änderungsverlauf

## 2026-12-01

### Aufkleber unter der Animation abgedeckt
- Die Fläche des Aufklebers (inkl. ca. 1,5 cm Papierrand) wird mit dem passenden Ausschnitt des Original-Deckelfotos übermalt – unter der Animation ist vom Aufkleber nichts mehr zu sehen.
- Die Abdeckung wird aus dem QR-Code berechnet und passt damit zu jeder Druckgröße des Aufklebers.
- In der Vorschau beim Einmessen wird die QR-Umrandung nicht mehr eingeblendet.

### Einstellungen, Einmessen, Erkennung, Tageskarte, Aufkleber-PDF
- Startseite: „UNSER LEGO“ → „UNSERE“; „Anderen Tag ansehen“ → **Einstellungen** (ohne PIN).
- Einstellungen: Tag wählen (neue PIN), Deckel einmessen mit Statusanzeige, Einmessung zurücksetzen, QR-Aufkleber.
- **Deckel einmessen neu:** Standbild, Ecken antippen und danach verschieben; Eckkreise mit ausgeschnittenem Viertel, das sich an den Deckelkanten ausrichtet; Lupe beim Ziehen; alle vier mit „Fertig“ bestätigen; Vorschau mit „Speichern“ / „Ecken korrigieren“. Das Hinweisfeld lässt Antippen durch und blendet sich beim Ziehen aus.
- **Erkennung QR + Wangen:** QR-Suche in voller Auflösung bzw. im Ausschnitt um die letzte Fundstelle, `BarcodeDetector` auf Android; die Wangen dienen als zusätzliche Messpunkte (gewichtete, normalisierte Ausgleichsrechnung); kurze QR-Aussetzer werden über die Wangen überbrückt; adaptive Glättung. Im Test mit nachgestellten Kamerabildern sank die Abweichung an den Deckelecken von bis zu 18 auf 0–4 Bildpunkte.
- Einmessung speichert jetzt auch die Wangenpositionen (`ak-lid-v2`); alte Einmessungen (`ak-lid-v1`) funktionieren weiter.
- Tageskarte klappt nach 5 s zu einer schmalen Leiste zusammen; Tipp klappt sie auf.
- QR-Aufkleber als A4-PDF mit Schnittmarken in drei Größen; Hinweistext außerhalb des Aufklebers; Ausgabe über das Teilen-Menü (Drucken funktionierte in der Home-Bildschirm-App nicht).
- Kamera läuft nach dem Schließen einer Anleitung zuverlässig weiter.

### Schneemann-Deckel
- Leuchtrahmen und Lichterkette folgen der Kontur des Deckels statt eines Rechtecks um den QR-Code.
- Schneemann aus dem Deckelfoto freigestellt und animiert (Wackeln, Hut, Grinsen, Wangen, Blinzeln).
- Erste Version von „Deckel einmessen“ (vier Ecken antippen).
- Ohne Kamera wird der Schneemann-Deckel statt einer gezeichneten Geschenkkiste gezeigt.

## 2026-11-30

### Bauanleitung im eigenen Betrachter
- PDFs öffnen in der App (PDF.js) mit Seitenzahl, Zoom und Schließen-Kreuz, das beim Antippen erscheint; Android-Zurück-Taste schließt.
- iOS: Kamerabild bleibt nach „Zurück“ und erneutem Scannen im Vollbild.

### iOS-Korrekturen
- Melodie wird vorab gerendert und über ein Audio-Element abgespielt (iOS hat Web Audio stummgeschaltet).
- Kamerafreigabe wird wiederverwendet, damit iOS nicht bei jedem Scan neu fragt.

### PWA, PIN
- App-Icon (Kalenderblatt mit Geschenkbox, Stern und Beutel), Manifest, Offline-Cache.
- PIN-Sperre für den Tagessprung.

### Erste Version
- Scan-App mit Melodie, Lichteffekten und Tageskarte; Rätsel-Tipps an Tag 1–4, Filmabend an Tag 5.
- 24 Bauanleitungen als einzelne PDFs mit Titelseite und Tagesnummer.
- QR-Aufkleber zum Drucken.
