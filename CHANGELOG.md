# Änderungsverlauf

Die Versionsnummer steht unten auf der Startseite der App; ein Tipp darauf zeigt diesen Verlauf in Kurzform. Bei neuen Änderungen die Liste `VERSIONS` in `index.html`, diese Datei und den Git-Tag (`vX.Y` bzw. `vX.Y.Z`) ergänzen.

## Versionierung

Die Nummern folgen dem Schema **Haupt.Neben.Korrektur**:

| Stelle | Wann erhöhen | Beispiel |
|---|---|---|
| **Hauptversion** (X.0) | große neue Funktion, die die App spürbar verändert | 1.3 Schneemann-Deckel, 2.0 Baufortschritt |
| **Nebenversion** (X.Y) | neue Funktion oder sichtbare Erweiterung innerhalb eines Bereichs | 2.1 Nächsten Tag vorbereiten, 2.2.1 Aufkleber im Querformat |
| **Korrektur** (X.Y.Z) | Fehlerbehebung oder kleine Anpassung ohne neue Funktion | 1.1.1 iPhone-Audio, 1.4.1 Aufkleber abgedeckt |

Jede Version hat einen Git-Tag auf dem passenden Commit.

| Version | Inhalt | Commit |
|---|---|---|
| [2.2.1](https://github.com/Lazo7/adventskiste/tree/v2.2.1) | Aufkleber im Querformat | [`v2.2.1`](https://github.com/Lazo7/adventskiste/commits/v2.2.1) |
| [2.2](https://github.com/Lazo7/adventskiste/tree/v2.2) | Galerie im Baufortschritt | [`v2.2`](https://github.com/Lazo7/adventskiste/commits/v2.2) |
| [2.1](https://github.com/Lazo7/adventskiste/tree/v2.1) | Nächsten Tag vorbereiten, bedruckte Steine, Musik | [`v2.1`](https://github.com/Lazo7/adventskiste/commits/v2.1) |
| [2.0](https://github.com/Lazo7/adventskiste/tree/v2.0) | Baufortschritt | [`v2.0`](https://github.com/Lazo7/adventskiste/commits/v2.0) |
| [1.5](https://github.com/Lazo7/adventskiste/tree/v1.5) | Startseite und Versionshinweis | [`v1.5`](https://github.com/Lazo7/adventskiste/commits/v1.5) |
| [1.4.1](https://github.com/Lazo7/adventskiste/tree/v1.4.1) | Aufkleber unter der Animation abgedeckt | [`v1.4.1`](https://github.com/Lazo7/adventskiste/commits/v1.4.1) |
| [1.4](https://github.com/Lazo7/adventskiste/tree/v1.4) | Einstellungen, Einmessen, Erkennung, Aufkleber-PDF | [`v1.4`](https://github.com/Lazo7/adventskiste/commits/v1.4) |
| [1.3](https://github.com/Lazo7/adventskiste/tree/v1.3) | Schneemann-Deckel | [`v1.3`](https://github.com/Lazo7/adventskiste/commits/v1.3) |
| [1.2](https://github.com/Lazo7/adventskiste/tree/v1.2) | Bauanleitung im eigenen Betrachter | [`v1.2`](https://github.com/Lazo7/adventskiste/commits/v1.2) |
| [1.1.1](https://github.com/Lazo7/adventskiste/tree/v1.1.1) | iOS-Korrekturen | [`v1.1.1`](https://github.com/Lazo7/adventskiste/commits/v1.1.1) |
| [1.1](https://github.com/Lazo7/adventskiste/tree/v1.1) | PWA, PIN | [`v1.1`](https://github.com/Lazo7/adventskiste/commits/v1.1) |
| [1.0](https://github.com/Lazo7/adventskiste/tree/v1.0) | Erste Version | [`v1.0`](https://github.com/Lazo7/adventskiste/commits/v1.0) |

## 2026-12-02

### Version 2.2.1 – Aufkleber im Querformat
<sub>Tag [`v2.2.1`](https://github.com/Lazo7/adventskiste/releases/tag/v2.2.1)</sub>

- **QR-Aufkleber im Querformat 4 : 3:** gleiche Höhe wie bisher, dafür breiter. Der QR-Code sitzt links und ist rund 1,5-mal so groß, der Text („UNSERE Adventskiste für Karla, Andrea & Lazo – Hier scannen“) steht rechts daneben.
- Größen **16 × 12 cm, 20 × 15 cm, 25 × 18,75 cm** (Höhen wie bisher 12 / 15 / 18,75 cm); die PDF ist jetzt A4 quer mit Schnittmarken.
- Der neue Aufkleber hat eine eigene Kennung im QR-Code (`#adventskiste-q`). Die App erkennt, welcher Aufkleber auf der Kiste klebt, und deckt jeweils die richtige Fläche ab.
- Die Einmessung merkt sich, mit welchem Aufkleber sie gemacht wurde. Klebt ein anderer Aufkleber auf der Kiste, leuchtet bis zum neuen Einmessen nur der Rahmen um den QR-Code, und die App weist darauf hin.
- Offline-Cache auf v11.

## 2026-12-01

### Version 2.2 – Galerie im Baufortschritt
<sub>Tag [`v2.2`](https://github.com/Lazo7/adventskiste/releases/tag/v2.2)</sub>

- „Baufortschritt“ öffnet jetzt eine **Galerie** statt direkt Kamera oder Diashow.
- **Oben:** Vorschaubild der Sequenz mit Play-Knopf; Tipp spielt sie im Vollbild (mit „Als Video speichern“).
- **Mitte:** antippbares Wort **„von vorne / von hinten“** (an Tag 24 zusätzlich „rundherum“). Es schaltet die Sequenz und das Tagesbild um. Die Sequenzen von vorne und von hinten enden mit dem Finale rundherum.
- **Unten:** einzelne Tage mit Pfeilen oder Wischen durchblättern (nur Tage mit Fotos), bei „rundherum“ die 12 Finale-Fotos. Ein Tipp zeigt das Foto groß mit „Neu fotografieren“.
- **„Heute fotografieren“** in der Galerie, hervorgehoben solange die Fotos des Tages fehlen, sonst „Heute neu fotografieren“. Nach dem Fotografieren landet man in der Galerie beim neuen Tag.
- Videodatei heißt jetzt nach der Ansicht, z. B. `Adventskiste_Baufortschritt_vorne.mp4`.
- Offline-Cache auf v10.

### Version 2.1 – Nächsten Tag vorbereiten, bedruckte Steine, Musik
<sub>Tag [`v2.1`](https://github.com/Lazo7/adventskiste/releases/tag/v2.1)</sub>

- Neuer Menüpunkt **Nächsten Tag vorbereiten** auf der Startseite: zeigt Tag und Beutelnummer des nächsten Tages, wie viele Tüten mit dieser Nummer bereitgelegt werden müssen und ob der Stickerbogen gebraucht wird – mit Bild jedes Stickers aus der Anleitung.
- **Tüten je Beutel** (Einstellungen): für jeden der 24 Beutel in Bau-Reihenfolge die Anzahl der Tüten, mit − und +. Vorbelegt: Beutel 2 und 3 je 2 Tüten, sonst 1.
- **Bedruckte Steine statt Sticker** (Einstellungen): Wer die Sticker durch bedruckte Steine ersetzt, sieht statt „Sticker“ die passenden bedruckten Steine („ersetzt Sticker 25 – Michael-Jordan-Aufsteller“).
- Tageskarte nach dem Scannen: Knopf „Sticker (n)“ bzw. „Steine (n)“ an Tagen, an denen Sticker angebracht werden.
- Sticker-Zuordnung aus den 24 Anleitungen ermittelt (Tage 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 19, 21, 23, 24); Bilder unter `assets/sticker/`.
- **Musik im Baufortschritt:** Diashow und Video spielen jetzt das Glocken-Motiv aus „Schtschedryk“ (Carol of the Bells, Leontowytsch 1916, gemeinfrei). In den Einstellungen lässt sich stattdessen eine eigene Musikdatei wählen; sie bleibt nur auf dem Gerät und wird auch ins Video übernommen. „Standardmusik“ stellt zurück. Beim Scannen bleibt Jingle Bells.
- Offline-Cache auf v9.

### Version 2.0 – Baufortschritt
<sub>Tag [`v2.0`](https://github.com/Lazo7/adventskiste/releases/tag/v2.0)</sub>

- Neuer Menüpunkt **Baufortschritt** auf der Startseite: Nach dem Bauen macht man zwei Fotos (schräg von vorne, schräg von hinten); jedes Foto kann übernommen oder wiederholt werden.
- **Geisterbild:** Das Foto vom Vortag liegt halbdurchsichtig über dem Kamerabild, damit jeden Tag aus derselben Perspektive fotografiert wird (abschaltbar).
- **Finale an Tag 24:** zusätzlich 12 Fotos rundherum, selbst ausgelöst, „Letztes wiederholen“ möglich.
- Sind die Fotos des Tages vorhanden, spielt ein erneuter Tipp auf „Baufortschritt“ die Diashow: erst alle Tage von vorne, dann von hinten, dann das Finale (zweimal rundherum), mit Überblendung, Tagesbeschriftung und Melodie.
- **Als Video speichern:** Die Diashow wird im Browser als Video aufgenommen (MP4 bzw. WebM, mit Musik) und über das Teilen-Menü weitergegeben.
- **Fotos sichern / importieren** (Einstellungen): Sicherung als ZIP mit sprechenden Dateinamen (`Adventskiste_Tag01_Beutel02_1-vorne.jpg`, `…_2-hinten.jpg`, `Adventskiste_Tag24_Beutel24_3-rund-01.jpg`); zusätzlich steht in jedem Foto eine EXIF-Beschreibung (`Adventskiste;Tag=01;Beutel=02;Ansicht=vorne;Nr=00`) samt Aufnahmedatum. Import nimmt ZIP-Dateien oder einzelne Fotos und ordnet sie über EXIF oder Dateinamen wieder richtig ein – zum Übertragen auf ein anderes Gerät oder nach dem Löschen des Speichers.
- Fotos liegen im Browser-Speicher (IndexedDB `ak-fotos`) des Geräts; die App bittet um dauerhaften Speicher.
- „Einstellungen“ sitzt jetzt ganz unten über dem Versionshinweis.

### Version 1.5 – Startseite und Versionshinweis
<sub>Tag [`v1.5`](https://github.com/Lazo7/adventskiste/releases/tag/v1.5)</sub>

- Startseite: „UNSERE LEGO“ über dem Titel.
- Versionshinweis ganz unten auf der Startseite; Tipp darauf öffnet „Was ist neu?“ mit allen Versionen.

### Version 1.4.1 – Aufkleber unter der Animation abgedeckt
<sub>Tag [`v1.4.1`](https://github.com/Lazo7/adventskiste/releases/tag/v1.4.1)</sub>

- Die Fläche des Aufklebers (inkl. ca. 1,5 cm Papierrand) wird mit dem passenden Ausschnitt des Original-Deckelfotos übermalt – unter der Animation ist vom Aufkleber nichts mehr zu sehen.
- Die Abdeckung wird aus dem QR-Code berechnet und passt damit zu jeder Druckgröße des Aufklebers.
- In der Vorschau beim Einmessen wird die QR-Umrandung nicht mehr eingeblendet.

### Version 1.4 – Einstellungen, Einmessen, Erkennung, Tageskarte, Aufkleber-PDF
<sub>Tag [`v1.4`](https://github.com/Lazo7/adventskiste/releases/tag/v1.4)</sub>

- „Anderen Tag ansehen“ → **Einstellungen** (ohne PIN).
- Einstellungen: Tag wählen (neue PIN), Deckel einmessen mit Statusanzeige, Einmessung zurücksetzen, QR-Aufkleber.
- **Deckel einmessen neu:** Standbild, Ecken antippen und danach verschieben; Eckkreise mit ausgeschnittenem Viertel, das sich an den Deckelkanten ausrichtet; Lupe beim Ziehen; alle vier mit „Fertig“ bestätigen; Vorschau mit „Speichern“ / „Ecken korrigieren“. Das Hinweisfeld lässt Antippen durch und blendet sich beim Ziehen aus.
- **Erkennung QR + Wangen:** QR-Suche in voller Auflösung bzw. im Ausschnitt um die letzte Fundstelle, `BarcodeDetector` auf Android; die Wangen dienen als zusätzliche Messpunkte (gewichtete, normalisierte Ausgleichsrechnung); kurze QR-Aussetzer werden über die Wangen überbrückt; adaptive Glättung. Im Test mit nachgestellten Kamerabildern sank die Abweichung an den Deckelecken von bis zu 18 auf 0–4 Bildpunkte.
- Einmessung speichert jetzt auch die Wangenpositionen (`ak-lid-v2`); alte Einmessungen (`ak-lid-v1`) funktionieren weiter.
- Tageskarte klappt nach 5 s zu einer schmalen Leiste zusammen; Tipp klappt sie auf.
- QR-Aufkleber als A4-PDF mit Schnittmarken in drei Größen; Hinweistext außerhalb des Aufklebers; Ausgabe über das Teilen-Menü (Drucken funktionierte in der Home-Bildschirm-App nicht).
- Kamera läuft nach dem Schließen einer Anleitung zuverlässig weiter.

### Version 1.3 – Schneemann-Deckel
<sub>Tag [`v1.3`](https://github.com/Lazo7/adventskiste/releases/tag/v1.3)</sub>

- Leuchtrahmen und Lichterkette folgen der Kontur des Deckels statt eines Rechtecks um den QR-Code.
- Schneemann aus dem Deckelfoto freigestellt und animiert (Wackeln, Hut, Grinsen, Wangen, Blinzeln).
- Erste Version von „Deckel einmessen“ (vier Ecken antippen).
- Ohne Kamera wird der Schneemann-Deckel statt einer gezeichneten Geschenkkiste gezeigt.

## 2026-11-30

### Version 1.2 – Bauanleitung im eigenen Betrachter
<sub>Tag [`v1.2`](https://github.com/Lazo7/adventskiste/releases/tag/v1.2)</sub>

- PDFs öffnen in der App (PDF.js) mit Seitenzahl, Zoom und Schließen-Kreuz, das beim Antippen erscheint; Android-Zurück-Taste schließt.
- iOS: Kamerabild bleibt nach „Zurück“ und erneutem Scannen im Vollbild.

### Version 1.1.1 – iOS-Korrekturen
<sub>Tag [`v1.1.1`](https://github.com/Lazo7/adventskiste/releases/tag/v1.1.1)</sub>

- Melodie wird vorab gerendert und über ein Audio-Element abgespielt (iOS hat Web Audio stummgeschaltet).
- Kamerafreigabe wird wiederverwendet, damit iOS nicht bei jedem Scan neu fragt.

### Version 1.1 – PWA, PIN
<sub>Tag [`v1.1`](https://github.com/Lazo7/adventskiste/releases/tag/v1.1)</sub>

- App-Icon (Kalenderblatt mit Geschenkbox, Stern und Beutel), Manifest, Offline-Cache.
- PIN-Sperre für den Tagessprung.

### Version 1.0 – Erste Version
<sub>Tag [`v1.0`](https://github.com/Lazo7/adventskiste/releases/tag/v1.0)</sub>

- Scan-App mit Melodie, Lichteffekten und Tageskarte; Rätsel-Tipps an Tag 1–4, Filmabend an Tag 5.
- 24 Bauanleitungen als einzelne PDFs mit Titelseite und Tagesnummer.
- QR-Aufkleber zum Drucken.
