# Unsere Adventskiste

Eine kleine Web-App (PWA) für unseren LEGO-Adventskalender 2026: Die 24 Beutel eines LEGO-Sets liegen in einer weihnachtlichen Kiste mit Schneemann-Deckel. Wer den QR-Aufkleber auf dem Deckel scannt, sieht den Schneemann wackeln und grinsen, eine Lichterkette leuchtet um den Deckel und eine Melodie spielt. Danach zeigt die App, welcher Beutel heute dran ist, und öffnet die passende Bauanleitung.

**Online:** https://lazo7.github.io/adventskiste/

---

## Funktionen

| Bereich | Was passiert |
| --- | --- |
| Startseite mit Heute-Karte | Tag, Beutel und die Schritte Scannen · Bauen · Foto. Der große Knopf zeigt den nächsten Schritt: „Kiste scannen“, nach dem Scan „Weiter bauen“ (öffnet die Anleitung des Tages) und „Foto vom Tag“, nach dem Foto „Geschafft!“ mit Blick auf morgen. Vor dem Scan gibt es keine Anleitung, damit das Rätsel nicht verraten wird. Bauen gilt mit dem Foto als fertig; ohne Foto bleibt der Schritt offen. |
| Kiste scannen | Kamera erkennt den QR-Aufkleber, legt Schneemann-Animation, Leuchtrahmen und Lichterkette perspektivisch auf den Deckel, spielt eine Melodie und zeigt die Tageskarte. „Zurück“ ist immer da; nach 10 s ohne Erkennung ein Tipp, nach 20 s Hilfe mit „Beenden“; bricht die Kamera ab, gibt es „Neu starten“ oder „Zum Menü“. |
| Schneemann-Animation | Seit 3.8 in 3D (`modelle/schneemann/`, three.js): Auf dem Deckel entsteht eine Schneefläche, darauf baut sich ein Schneemann aus 348 Steinen auf (erster Scan des Tages ca. 17 s, weitere Scans 3 s, Antippen überspringt). Danach bewegt er Kopf, Arme, Mund und Hut und spricht seinen Satz (`assets/ton/`, austauschbar über `ton.json`): erster Scan freudig, weitere Scans traurig und müde, noch nicht gepackte Kiste verschmitzt, an Heiligabend der in der Wichtelwerkstatt gewählte Satz. Ohne WebGL 2 läuft die bisherige 2D-Animation (Schneemann rollt sich vom Deckel hoch). |
| Tageskarte | Tag, Beutelnummer und Text des Tages. Klappt nach 5 Sekunden zu einer schmalen Leiste zusammen, Tipp klappt sie wieder auf. |
| Bauanleitung | Öffnet die PDF des Tages im eigenen Betrachter (PDF.js) mit Seitenzahl, Zoom (+/−) und Schließen-Kreuz. Bereits geöffnete Anleitungen sind offline verfügbar. |
| Ohne Kamera | Zeigt den Schneemann-Deckel als Bild; Antippen startet Animation und Melodie. |
| Melodie | „Jingle Bells“ an allen Tagen, „Stille Nacht“ an Heiligabend (gemeinfrei, im Browser erzeugt). |
| Galerie | Übersicht (ab 3.19) mit Story, „Tag für Tag“, „Rundherum“, „Im Haus“ und „In 3D“ (ab 3.22), je Jahrgang. „Tag für Tag“: oben die Sequenz, darunter der Schalter vorne/hinten und die einzelnen Tage zum Durchblättern. Fotos: zwei pro Tag (schräg vorne/hinten) mit Geisterbild vom Vortag. Diashow aller Tage mit „Carol of the Bells“ (Glocken-Motiv aus „Schtschedryk“, gemeinfrei) oder eigener Musik, als Video speicherbar. |
| Nächsten Tag vorbereiten | Tag und Beutelnummer von morgen, Anzahl der Tüten mit dieser Nummer und die benötigten Sticker bzw. bedruckten Steine mit Bild. Bei „Nach Bestätigung“: Knopf „Vorbereitung abgeschlossen“; ab 3.4 wird das Zurücksetzen per Schieberegler (nach links, Grün → Grau → Rot) mit Rückfrage gemacht. Ab 3.9: Ist der heutige Tag noch nicht fertig, steht oben „Noch nicht gebaut“ mit **„Auf morgen verschieben“** (siehe Tag nicht geschafft). |
| Heute-Karte (ab 3.9.1) | Die Überschrift zeigt den Stand des Tages: „Beutel 17“ (scannen), „Beutel 17 bauen“, „Beutel 17 ist gebaut! Weiter mit dem Foto“, „Geschafft!“; am Doppeltag „Beutel 16 und 17“ und „Tag 16 ist fertig! Weiter mit Beutel 17“. |
| Tag nicht geschafft (ab 3.9) | „Auf morgen verschieben“ in „Nächsten Tag vorbereiten“: Der Beutel bleibt in der Kiste, die Vorbereitung zeigt beide Beutel („liegt schon drin“ / „dazulegen“), zurücknehmen per Regler mit Rückfrage. Am nächsten Tag ein Scan für beide; die Heute-Karte zeigt „Tag 16 + 17“ mit Tagespillen und führt der Reihe nach durch Bauen 16 → Foto 16 → Bauen 17 → Foto 17. Bleibt wieder ein Tag liegen, reihen sich die Tage weiter auf (ältester zuerst). Ein verschobener Tag gilt als fertig, wenn seine Fotos da sind. |
| Requests | Über die Versionsnummer → Versionen → Requests: nach Status gruppiert (Neu, Geplant, Umgesetzt, Geparkt), „Neuer Request“, bearbeiten, löschen mit Rückfrage, kopieren oder als .txt teilen; Sync mit `requests.json` im Repo. |
| Einstellungen und Wichtelwerkstatt | Eine Seite mit gruppierten Listen. Frei: Musik in der Galerie, Einführung. Hinter der PIN die **Wichtelwerkstatt**: Heute und morgen (Tag wählen, Nächsten Tag vorbereiten, neuer Tag und volle Kiste), Kiste einrichten (Deckel einmessen, QR-Aufkleber), Bauen (bedruckte Steine, Beutelzuordnung, alle Anleitungen), Fotos, Werkstatt (PIN, Requests-Sync), Zurücksetzen mit Rückfrage. Offen bis „Werkstatt abschließen“, App zu oder 10 Minuten ohne Tippen. Ab 3.18 PIN über eine Karte mit Zahlenfeld (neue PINs haben 4 Ziffern); Vorbereiten, Verschieben und Zurücknehmen fragen nicht noch einmal. |
| Einführung | Beim ersten Start sechs Karten mit Einrichtung der PIN; wieder aufrufbar in den Einstellungen. |
| Sync mit GitHub | Ein Schlüssel für Requests und Einstellungen (Wichtelwerkstatt → „Sync mit GitHub“). Abgeglichen werden Tageswechsel, bedruckte Steine, Beutelanzahl, QR-Format, „Vorbereitung bestätigt“, Einmessung, „heute schon gescannt“, ab 3.9 die verschobenen Tage (`late`) und die PIN über [`settings.json`](settings.json); die neueste Änderung gewinnt. Geräte ohne Schlüssel lesen nur und zeigen „Nur hier“ für lokale Änderungen. Abgleich beim Start, beim Zurückkehren in die App, ab 3.9.1 in den ersten 5 Minuten auf der Startseite jede Minute, beim Öffnen der Einstellungen, nach jeder Änderung, vor dem Scan und mit „Jetzt abgleichen“. Einführung, eigene Musik und Fotos bleiben auf dem Gerät. |
| Navigation | „Zurück“ oben links auf jeder Unterseite, dazu Wischen vom linken Rand nach rechts (in der installierten App). Auf dem iPad stehen Listen mittig mit höchstens 560 px Breite. |
| Knöpfe und Symbole (ab 3.10) | Drei Größen für die ganze App: groß 64 px mit weißem Rahmen (Schritte des Tages, Tagesfoto, alle Schieberegler), mittel 52 px (Nebenaktionen, Rückfragen), klein 44 px (Zurück, Umschalter, Pfeile, Listenknöpfe). Stehen Knöpfe in einer Reihe, gilt für alle die größte Stufe. Symbole (Blättern, −, +, ×, Drehen, AR) sind gezeichnet und sitzen mittig; runde Symbolknöpfe sehen aus wie der Knopf im Regler (weißer Kreis, Rahmen, Symbol dunkel). |
| Galerie (ab 3.10) | Auf einem Gerät, das nicht führend fotografiert, sind „Heute fotografieren“ und „Neu fotografieren“ (Großansicht) Schieberegler mit Schloss. Quer: Tagesfoto links, Sequenz rechts, darunter der Foto-Regler; iPhone quer mit zwei gleich breiten Spalten. Großansicht: Foto mittig über der Leiste, mit zwei Fingern oder Doppeltippen vergrößern (bis 3-fach), gezoomt füllt das Foto den Bildschirm, einmal tippen blendet Leiste und Knöpfe ein/aus. In der Anleitung vergrößert Doppeltippen an der Stelle und wieder zurück. |
| Themes (ab 3.11, Schnittstelle ab 3.15, eigene Nummern ab 3.16, Motive und Szene ab 3.17) | Wichtelwerkstatt → Aussehen → Theme: **Automatisch** (an Tag 19 Battleplan, sonst Standard), **Standard**, **Battleplan** und alle weiteren aus `themes/themes.json`; mit GitHub abgeglichen (`theme`). Darunter **Hell oder dunkel** (Wie Gerät · Hell · Dunkel, je Gerät, `ak-mode`). Farben über Rollen `--c-…`; ein neues Theme = Ordner + Eintrag in der Liste, kein App-Code – Anleitung `themes/LIESMICH.md`. Battleplan zeichnet Formen mit `lib/bp-theme.js` (Rough.js), seit 3.15 auch dunkel. |
| Version | Unten auf der Startseite; Tipp darauf öffnet „Versionen“ mit Änderungsverlauf und Requests. Schema Haupt.Neben.Korrektur, siehe [CHANGELOG](CHANGELOG.md#versionierung). |
| Installierbar | Als App auf dem Home-Bildschirm (iOS: Teilen → „Zum Home-Bildschirm“, Android: „App installieren“). |

### Tagesablauf

- **Tag 1–4:** Rätsel-Tipps statt Filmszenen – das Set soll bis zum Filmabend geheim bleiben.
- **Tag 5:** Filmabend – Auflösung und alle bisherigen Filmmomente gesammelt.
- **Tag 6 (Nikolaus):** Beutel 1 – der Van der Banditen.
- **Tag 7–24:** ein Filmmoment pro Tag; Tag 24 ist das Finale.

Zuordnung Tag → Beutel: Tag 1–5 = Beutel 2–6, Tag 6 = Beutel 1, ab Tag 7 = gleiche Nummer.

---

## Bedienung

### Einstellungen (unten auf der Startseite)

Alles außer Musik und Einführung liegt in der **Wichtelwerkstatt** und braucht die PIN.


- **Tag wählen** – springt auf einen anderen Tag.
- **Deckel einmessen** – siehe unten.
- **Einmessung zurücksetzen** – löscht die gespeicherte Einmessung (mit Rückfrage).
- **Bedruckte Steine statt Sticker** – zeigt überall die bedruckten Steine, die die Sticker ersetzen.
- **Beutelzuordnung** – Liste der 24 Tage mit Beutelnummer und Tütenzahl; heute hervorgehoben, erledigte Tage ausgegraut. Antippen öffnet die Beutelansicht.
- **Musik im Fotoalbum** – „Standard (Carol of the Bells)“ oder „Eigene wählen …“ für Diashow und Video; die Datei bleibt nur auf dem Gerät.
- **QR-Aufkleber** – Umschalter **Hochformat** (ursprünglicher Aufkleber, 9 × 12, 11,25 × 15 oder 14 × 18,75 cm, A4 hoch) oder **Querformat** (QR-Code links größer, Text rechts; 16 × 12, 20 × 15 oder 25 × 18,75 cm, A4 quer). Erzeugt eine PDF mit Schnittmarken und öffnet das Teilen-Menü. Auf 100 % drucken. Beide Aufkleber werden erkannt; nur beim Wechsel auf den anderen Aufkleber einmal „Deckel einmessen“.

### Beutelansicht (ab 3.2)

Erscheint vor jeder Anleitung („Weiter bauen“ bzw. „Bauanleitung“ nach dem Scan, dann „Zur Anleitung“), in der Beutelzuordnung beim Antippen eines Tages und bei „Nächsten Tag vorbereiten“ für den nächsten Tag. Oben das Beutelsymbol aus der Anleitung mit Nummer, bei mehreren Tüten „×n“, darunter in derselben Box der Hinweis, wie viele Tüten bereitliegen. Die Tütenzahl lässt sich ab 3.4 nur noch in der Beutelzuordnung und bei offener Wichtelwerkstatt ändern: „×n“ antippen, Rückfrage bestätigen, dann Minus/Plus und „Fertig“. Darunter je nach Einstellung „Bedruckte Steine statt Sticker“:
- **Sticker:** der Bogen in 3D, die Sticker des Tages rot markiert (`assets/3d/boegen/`).
- **Bedruckte Steine:** die Teile in 3D in Anleitungsperspektive mit Anzahl (`assets/3d/teile/`); die Tür mit Sticker 8 und 10 als Drehanimation.

Hochformat untereinander. Querformat (ab 3.4): Überschriften in einer Zeile, Beutelbox und Steine auf einer Linie und gleich hoch, die Beutelbox schmal; auf dem iPad mit festen Maßen mittig. Die Bilder lädt die App beim ersten Ansehen und hält sie dann offline vor.

Sticker-Tage: 3, 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 19, 21, 23, 24 (Tabelle `STK` in `index.html`). Bogen 1 = Sticker 1–25, Bogen 2 (Spiegelfolie) = 26–34. Die 3D-Bilder entstehen aus der LDraw™-Teilebibliothek (ldraw.org, CC BY 4.0) und den eingescannten Bögen.

### In 3D und AR (ab 3.22, AR ab 3.3)

In der Galerie die Kachel „In 3D“, auf allen Geräten. Oben „Haus / Schneemann“, unten „In AR auf den Tisch“ (iPhone und iPad: Apple AR Quick Look mit USDZ; Android: Scene Viewer mit GLB; sonst fehlt der Knopf). Gesten wie in der Großansicht: ein Finger dreht, zwei Finger zoomen, Doppeltippen rein und raus.

- **Haus** (`lib/ansicht3d.js`, `modelle/haus/haus3d.bin`): Der Regler am Rand hat fünf Rasten (Ganzes Haus, Dachboden, Obergeschoss, Erdgeschoss, Keller), die Steine schweben nach oben weg. Gezeichnet wird nur bei Bewegung; wird es zu langsam, sinkt die Auflösung, solange sich etwas bewegt. In AR bleibt das Haus ganz, in Originalgröße, mit fünf einfachen Figuren.
- **Frei ab:** frühere Jahrgänge immer, sonst am 24.12. nach dem Bauen und an allen Tagen danach (außer ein verschobener Tag fehlt noch). Vorher zeigt die Kachel den Schneemann, das Haus ist ein Schatten mit Schloss. Der Schalter „Haus vor Tag 24 zeigen“ (Wichtelwerkstatt → Fotos, `ak-ar`: 2026 „1“, danach das Jahr) gilt nur für die laufende Saison.
- **Schneemann:** ohne Aufbau bewegt er sich still. „Aufbau“ zeichnet das obere Drittel der Kiste und baut ihn auf dem Deckel auf wie nach dem Scan, mit Stimme. In AR steht er auf einer runden Schneeplatte (12 cm) und bewegt sich in einer Schleife von 10 Sekunden, ohne Ton.
- Beim Verlassen wird der Grafikspeicher des Hauses freigegeben. Sticker am Modell folgen mit den Beutelabschnitten aus Studio.

### Galerie (vorher Fotoalbum, davor Baufortschritt)

- **Übersicht (ab 3.19):** Story groß oben, darunter vier Kacheln. Was fehlt, ist gestrichelt und lässt sich direkt aufnehmen. Ab zwei Jahrgängen steht oben der Umschalter.
- **Jahrgänge (ab 3.19):** Eine Saison beginnt am 1. November (`seasonY()`). 2026 liegt wie bisher in `ak-fotos`, `ak-plist`, `ak-prepared`, `ak-late` und in der Foto-Ablage ohne Ordner. Jedes spätere Jahr hat eigene Speicher mit Jahreszahl (`yk()`), in der Foto-Ablage und in der Sicherung den Ordner `2027/`.
- **Rundherum (ab 3.19):** Haus in die Mitte nehmen, auslösen, einmal langsam herumgehen. Alle 10° entsteht ein Bild (36, quadratisch, bis 1080 px), der Ring zeigt den Stand; „Fertig“ geht ab 12 Bildern, von Hand ab 6. In der Galerie mit dem Finger drehen oder als GIF teilen. Möglich ab Tag 24 und danach ohne Frist.
- **Ruhige Aufnahmen (ab 3.20):** Der Rahmen zeigt 80 % der Kamerabreite, der Rest ist Reserve. Foto vom Tag: `zielTick()` vergleicht das Kamerabild mit dem Vortag (Pfeil, Text, grüner Rahmen), `grabFrame()` rückt den Ausschnitt beim Auslösen zurecht. Rundherum: `rkRuhig()` rechnet vor dem Speichern ein Raummodell und schneidet ruhig aus. Die Rechnung steht in `lib/ruhig.js` (eigener Code). Vorhandene Fotos bleiben unverändert.
- **Im Haus (ab 3.19):** Plus-Kachel → „Frei aufnehmen“ oder Vorschlag → Foto oder Bewegung → Name. Bewegung wird ein GIF (480 px, bis 6 Sekunden; Ausschnitt, Tempo, hin und zurück); auch aus einem Video vom Gerät. Gespeichert in `ak-haus`, abgeglichen über `haus/` in der Foto-Ablage: Jedes Gerät mit Schlüssel lädt hoch und holt, je Aufnahme gilt die jüngste Änderung.
- **Schnittfunktion (ab 3.21):** Bis zu sechs Szenen (Bewegung oder Bild) werden ein GIF mit einer Farbtafel je Szene; ein einzelnes Bild bleibt ein Foto. Mehrere Szenen haben zusammen höchstens 20 Sekunden Bewegung. Die Szenen liegen ungeschnitten in `ak-szenen` (Bewegung als ZIP mit JPEG-Einzelbildern, Bild als JPEG), Reihenfolge und Schnitt stehen als `sz` in der Aufnahme. In der Foto-Ablage liegen sie unter `haus/szenen/`, in der Sicherung unter `Im Haus/<Jahr>/Szenen/`. „Bearbeiten“ in der Großansicht öffnet sie wieder; Aufnahmen von vor 3.21 zerlegt `lib/giflese.js` in eine Szene.
- **Story (ab 3.19):** je Tag Foto, Beutel und Satz der Tageskarte; läuft von selbst, rechts tippen weiter, links zurück, Halten pausiert. Zum Schluss dreht sich das Haus, wenn es eine Rundherum-Aufnahme gibt.
- **Tag für Tag:** Oben neben dem Titel der Umschalter „Vorne / Hinten“, darunter die Sequenz als breites Bild mit weißem Play-Dreieck (Tipp = Vollbild), dann das quadratische Tagesfoto mit dem Tag als Schild, ‹ › oder Wischen. Tipp aufs Tagesbild zeigt es groß mit „Drehen“ und „Neu fotografieren“; dort mit ‹ › oder Wischen zum nächsten Foto (ab 3.5). Vollbild und Großansicht zoomen weich aus dem angetippten Bild auf, schließen mit dem X oben rechts und zoomen wieder zurück. Alle Elemente der Galerie sind gleich breit (ab 3.5).
- **Format:** Angezeigt und ins Video übernommen wird die quadratische Bildmitte; das Original bleibt gespeichert. Quer fotografierte Bilder werden über den Lagesensor automatisch aufrecht gespeichert.
- **Fotos:** Nach dem Bauen auf der Startseite „Foto vom Tag“ (oder in der Galerie „Heute fotografieren“) tippen → Foto schräg von vorne → Foto schräg von hinten (jeweils „Übernehmen“ oder „Wiederholen“). Das Geisterbild vom Vortag hilft, dieselbe Perspektive zu treffen.
- **Ansehen:** Sequenz oben antippen. Im Vollbild: „Nochmal“, „Als Video speichern“ → „Video teilen“, zurück zur Galerie mit dem X oben rechts.
- **Bauen abgeschlossen (ab 3.6):** Unter der letzten Seite der Anleitung (geöffnet über „Weiter bauen“ bzw. die Scan-Karte) steht „Bauen abgeschlossen“. Danach ist „Bauen“ auf der Heute-Karte abgehakt und der rote Knopf zeigt „Foto vom Tag“. Wird über GitHub abgeglichen (`built`) und mit „Scan zurücksetzen“ zurückgesetzt.
- **Fotoliste (ab 3.6):** Jedes Gerät trägt in `settings.json` (`photos`) ein, welche Fotos es für welchen Tag hat (Gerätename automatisch: iPhone, iPad …). Die Listen werden zusammengeführt; für die eigenen Einträge gilt das eigene Gerät. Hat ein anderes Gerät die Fotos des Tages, zeigt die Heute-Karte „Geschafft!“ mit „Foto auf dem iPhone gemacht“, und der Hinweis auf ein fehlendes Foto entfällt. Schreiben können nur Geräte mit GitHub-Schlüssel.
- **Führendes Foto-Gerät (ab 3.7):** Das erste Gerät, das selbst fotografiert, ist führend (`lead`); beim ersten eigenen Foto bekommt es einen Namen (`devs`). Die Fotoliste (`plist`) hält je Foto fest, welches Gerät es gemacht hat und auf welchen Geräten es liegt. Auf den anderen Geräten ist „Foto vom Tag“ ein Schieberegler mit Schloss; die Galerie zeigt Fotos anderer Geräte mit einem kleinen Kamera-Symbol. Wichtelwerkstatt → „Geräte und Fotos“: Name, führendes Gerät, Liste mit Chip „fehlt hier“ bzw. Umschalter auf „lokal“, Sicherung importieren oder per AirDrop teilen. Die 3.6-Liste (`photos`) wird nicht mehr geschrieben.
- **Foto-Ablage (ab 3.12):** Privates Repo `Lazo7/adventskiste-fotos` (`tag-21/vorne.jpg` …, Inhaltsverzeichnis `index.json`). Das führende Gerät lädt seine Tagesfotos hoch – erstmals per Knopf „Fotos hochladen“ in „Geräte und Fotos“, danach von selbst; alle Geräte mit Schlüssel holen fehlende oder neuere Fotos beim Abgleich (Regeln wie beim Import: eigenes Foto wird Zweitfoto, ersetztes wird Vorversion). Der Schlüssel braucht dafür auch „adventskiste-fotos“ (Contents: Read and write). Neues Gerät: „Gerät hinzufügen“ zeigt 2 Minuten einen QR-Code mit Schlüssel und Gerätenamen, das neue Gerät scannt ihn unter „Sync mit GitHub“ → „QR-Code scannen“.
- **Request-Modus (ab 3.13, erweitert 3.14):** Requests → Zahnrad oben → „Request-Modus“ (gilt für alle Geräte, Sync-Schlüssel `reqmode`): Knopf am Rand (verschiebbar), zweimal schütteln, zwei Finger 0,9 s lange drücken (nicht in Kamera, Anleitung, Großansicht). Das Melde-Blatt hält die Ansicht als Bild fest (html2canvas – Kamerabild und 3D fehlen); bis zu 5 Bilder je Meldung über „+“: „Einfügen“ (Bild aus der Zwischenablage, z. B. iOS-Screenshot → „Kopieren und löschen“; ab 3.14.1), „Folgeansicht“ (nächste Ansicht festhalten) oder „Bild“ (Foto/Album). Sperrt Safari die festgehaltene Ansicht, hält die App sie vereinfacht fest (ab 3.14.1). Werkzeuge: Stift, Rechteck, Pfeil, Nummer, Schwärzen, Radierer, Zurück, Leeren; 4 Farben, fein/dick; Vollbild zum Markieren. Die erste Markierung einer Farbe schreibt „Bild n · Farbe:“ in den Text. Dazu Fehler/Idee und Kontext (Version, Gerät, Ansicht, Tag, Theme, Zeit). Ablage im privaten Repo `Lazo7/adventskiste-requests` unter `meldungen/<id>-1.jpg … -5.jpg` und zuletzt `meldungen/<id>.json` (`format: 2`); Bilder, die sich nicht lesen lassen, fehlen mit Grund in `fehler`; `festhalten`/`vereinfacht` sagen, welche Stufe geklappt hat. Theme-Dateien werden mit `?v=<Version>` geladen (`window.AKV` in index.html – bei jeder Lieferung mitziehen). Ohne Netz Warteschlange auf dem Gerät. Claude holt auf Zuruf und wöchentlich ab, trägt als Request ein und setzt den Verlauf des Repos neu auf; die App löscht Meldungen nach 14 Tagen. Der Schlüssel braucht dafür auch „adventskiste-requests“.
- **Welcher Tag (ab 3.5):** Ein Foto gehört zum gescannten und gebauten Tag ohne Foto, nicht zur Uhrzeit. Ist der neue Tag noch nicht gescannt und fehlt beim zuletzt gescannten Tag das Foto, fotografiert die App für diesen Tag („Tag 4 fotografieren“).
- **Verpasster Tag (ab 3.5):** Nach dem Scannen fragt die App, wenn vom Vortag das Foto fehlt: „Jetzt nachholen“ (vor dem Bauen sieht das Haus noch aus wie gestern; danach geht es normal weiter) oder „Ohne Foto weiter“. Sonst in der Wichtelwerkstatt per „Tag wählen“ nachfotografieren.
- **Ersetzen und Vorversionen (ab 3.5):** Vor dem Ersetzen vorhandener Fotos kommt eine Rückfrage. Pro Tag und Ansicht bleibt die zuletzt ersetzte Version erhalten. Wichtelwerkstatt → Fotos → „Fotos verwalten“: Fotos einem anderen Tag zuordnen (ein belegter Zieltag wird zur Vorversion) und Vorversionen zurückholen (die jetzigen Fotos werden dafür zur Vorversion).
- **Sichern/Übertragen:** Einstellungen → „Fotos sichern“ (ZIP, z. B. „In Dateien sichern“) bzw. „Fotos importieren“ auf dem anderen Gerät. Ab 3.5 enthält die Sicherung die Vorversionen im Ordner „Vorversionen“; beim Import werden ersetzte Fotos zur Vorversion. Ab 3.7 enthält sie außerdem `Adventskiste_Geraete.json` (welches Gerät welches Foto gemacht hat) und den Ordner „Zweitfotos“; beim Import vom führenden Gerät bleibt das eigene Foto als Zweitfoto erhalten. Dateinamen und EXIF-Beschreibung enthalten Tag, Beutel und Ansicht, damit die Reihenfolge immer rekonstruierbar ist.

### Deckel einmessen

Einmal pro Gerät nötig (Speicherung im Browser), und erneut, wenn der Aufkleber verschoben wurde. Der Aufkleber muss flach auf dem Deckel kleben.

1. Kamera so halten, dass Deckel und Aufkleber ganz im Bild sind; sobald der QR-Code grün umrandet ist: **Foto machen**.
2. Die vier Ecken nacheinander grob antippen (1 oben links … 4 unten links, „oben“ = Hutseite).
3. Die Eckkreise verschieben, bis jede Deckelecke genau im ausgeschnittenen Viertel sitzt – beim Ziehen erscheint eine Lupe.
4. **Fertig** → Vorschau prüfen → **Speichern** (oder **Ecken korrigieren**).

Beim Speichern misst die App zusätzlich die Position der beiden Wangen, damit die Animation später genauer sitzt.

---

## Technik

- **Eine Datei:** `index.html` enthält Oberfläche, Styles und Logik; kein Build-Schritt.
- **Erkennung:** [jsQR](https://github.com/cozmo/jsQR) im vollen Kamerabild bzw. in einem hochaufgelösten Ausschnitt um die letzte Fundstelle; auf Android zusätzlich die eingebaute `BarcodeDetector`-API zum schnellen Finden.
- **Ausrichtung:** Aus den vier QR-Ecken und den zwei Wangenmitten (Farberkennung „rosa auf weiß“) wird per gewichteter, normalisierter Ausgleichsrechnung eine Homographie bestimmt. Sie bildet die eingemessenen Deckelecken auf den Bildschirm ab; die Animation wird per CSS `matrix3d` perspektivisch aufgelegt und adaptiv geglättet. Ist der QR-Code kurz nicht lesbar, folgt die App bis zu 2,5 s nur den Wangen.
- **Einmessung:** Deckelecken und Wangen werden im Koordinatensystem des QR-Codes gespeichert (`localStorage`, Schlüssel `ak-lid-v2`).
- **Animation:** SVG mit SMIL-Animationen; Texturen aus einem entzerrten Foto des Deckels (`assets/`): `lid.webp` (ganzer Deckel), `body.webp` und `hat.webp` (freigestellter Schneemann), `patch.webp` (Hintergrund unter dem Schneemann). Die Helligkeit wird ans Kamerabild angepasst.
- **Audio:** Melodien werden mit `OfflineAudioContext` in WAV gerendert und über ein `<audio>`-Element abgespielt (funktioniert auf iOS auch bei Lautlos-Schalter und aktiver Kamera).
- **PDF:** Anleitungen mit [PDF.js](https://mozilla.github.io/pdf.js/) 3.11 (Legacy-Build); der Aufkleber wird im Browser gezeichnet und als PDF zusammengesetzt (Teilen über Web Share API).
- **Baufortschritt:** Fotos als JPEG mit EXIF-Beschreibung in IndexedDB (`ak-fotos`); Diashow auf Canvas, Video per `MediaRecorder` (Canvas-Stream + Melodie bzw. eigene Musik aus IndexedDB-Speicher `misc`); Sicherung als unkomprimiertes ZIP, Import liest ZIP (auch komprimiert) und Einzelbilder.
- **Offline:** Service Worker `sw.js` (Seite immer zuerst aus dem Netz, Bibliotheken und Bilder aus dem Cache, geöffnete Anleitungen werden mitgespeichert). Bei Änderungen an Dateien im Cache die Versionsnummer `CACHE` erhöhen.

### Dateien

| Pfad | Inhalt |
| --- | --- |
| `index.html` | App |
| `sw.js`, `manifest.webmanifest`, `icons/` | PWA (Offline-Cache, Installation, App-Icon) |
| `assets/` | Texturen für die Schneemann-Animation |
| `modelle/` | 3D-Modelle mit Liste `modelle.json` und `LIESMICH.md`: `schneemann/` (Bauplan, Darstellung, `ton/`), `haus/` (AR-Modell, Fassung für die 3D-Ansicht) |
| `lib/` | jsQR, qrcode-generator, PDF.js, three.js r170 (`three.module.min.js`, MIT), gifenc (`gifenc.esm.js`, MIT); eigener Code: `ruhig.js` (Bildvergleich für ruhige Aufnahmen), `giflese.js` (GIF in Einzelbilder zerlegen), `ansicht3d.js` (3D-Ansicht: Gesten, Haus mit Stockwerken) |
| `modell/` | Bauplan des 3D-Schneemanns als LDraw-Datei, Stückliste, Drehpunkte, Prüfskript |
| `tools/haus/haus_bauen.py` | Baut das Hausmodell für Apple AR aus der Studio-Datei (LDraw-Teile, USDZ) |
| `tools/haus/haus_app.py` | Baut aus derselben Datei `haus3d.bin` (3D-Ansicht, Steine nach Stockwerk) und `haus.glb` (Android) |
| `tools/haus/lage.py` | Prüft die Lage aller Teile im Haus: findet Teile, die in anderen stecken |
| `tools/schneemann/ar.py` | Baut den bewegten Schneemann für AR (`schneemann.usdz`, `schneemann.glb`) aus dem Bauplan |
| `tools/glb.py` | Schreibt GLB-Dateien nach den Vorgaben von Scene Viewer |
| `tools/test/drei_d.py` | Browser-Test der 3D-Ansicht: Schloss, Drehen, Zoomen, Stockwerke, Aufbau, AR-Verweise, Fehlerfälle, Themes und Formate (`--kurz` nur drei Formate) |
| `tools/test/pruefen.py` | Browser-Test (Playwright): Bedienwege, alle Themes, Geräteformate, Skriptfehler |
| `tools/test/galerie.py` | Browser-Test der Galerie: Rundherum, Im Haus, Story, Jahreswechsel, Foto-Ablage mit drei Geräten, Sicherung, Themes (`--kurz` ohne Themes) |
| `tools/test/ruhig.py` | Browser-Test der ruhigen Aufnahmen: Zielhilfe und Ausgleich mit gestelltem Kamerabild, Melde-Blatt, Lage der Knöpfe quer und hoch in allen Themes (`--kurz` nur zwei Themes) |
| `tools/test/schnitt.py` | Browser-Test der Schnittfunktion: Szenen, GIF-Ausgabe, zurück in den Editor, Foto-Ablage und Sicherung mit Szenen, Themes und Formate (`--kurz` nur zwei Themes; braucht Pillow) |
| `anleitungen/` | 24 Bauanleitungen als PDF (`Tag_XX_Beutel_Y.pdf`), jeweils mit Titelseite |

### Hinweise

- Die Seite ist öffentlich erreichbar (GitHub Pages).
- Die PIN steht nicht im Klartext im Code, nur ein Hash.
- Kamera nur über HTTPS bzw. als installierte App; iOS fragt in der Home-Bildschirm-App ggf. einmal pro Start nach der Kamera.

Änderungsverlauf: siehe [CHANGELOG.md](CHANGELOG.md).

## Versionen

Aktuell: **3.22**. Eine Hauptversion gibt es, wenn sich der tägliche Ablauf der Kinder ändert. Neue Funktionen, Bildschirme und eine neue Optik erhöhen die Nebenversion. Optionen, Anpassungen, korrigierte Daten und Fehlerbehebungen erhöhen die dritte Stelle. Die Richtlinie und alle Versionen mit Link zum Commit stehen im [Änderungsverlauf](CHANGELOG.md#versionierung).

## Requests und Review

Die App synchronisiert die Request-Liste mit [`requests.json`](requests.json). Geräte mit GitHub-Schlüssel (Einstellungen → Wichtelwerkstatt → „Sync mit GitHub“) schreiben, alle anderen lesen nur.

Review: Im Chat mit Claude „Requests prüfen“ sagen. Claude liest `requests.json`, bespricht die Punkte und setzt je Request:

| Feld | Bedeutung |
|---|---|
| `s` | Status: `neu`, `geplant`, `umgesetzt`, `geparkt` |
| `v` | geplante bzw. umgesetzte Version |
| `n` | kurze Notiz aus dem Review |
| `sm` | Zeitpunkt der Statusänderung (entscheidet beim Zusammenführen) |

Text und Status werden getrennt zusammengeführt, deshalb gehen Änderungen auf einem Gerät und ein Review gleichzeitig nicht verloren.
