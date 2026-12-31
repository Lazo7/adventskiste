# Änderungsverlauf

Die Versionsnummer steht unten auf der Startseite der App; ein Tipp darauf zeigt diesen Verlauf in Kurzform. Bei neuen Änderungen die Liste `VERSIONS` in `index.html` und diese Datei mit Link zum Commit ergänzen. Welche Stelle steigt, regelt der Abschnitt [Versionierung](#versionierung).

## Versionierung

Schema **Haupt.Neben.Korrektur**. Jede Lieferung bekommt eine eigene Nummer. Was man in der App nicht sieht (Doku, Tests, Offline-Cache), bekommt keine Nummer.

Zur Orientierung, der tägliche Ablauf der Kinder: Kiste scannen → Schneemann-Animation → Tageskarte → Anleitung → bauen → Foto.

| Stelle | Wann erhöhen | Beispiele |
|---|---|---|
| **Hauptversion** (X.0) | Der tägliche Ablauf der Kinder ändert sich spürbar, z. B. ein neuer Schritt. | 2.0 Baufortschritt (Foto als neuer Schritt) |
| **Nebenversion** (X.Y) | Neue Funktion oder neuer Bildschirm, auch für Eltern. Neue Optik bei gleicher Funktion. | 1.3 Schneemann-Deckel, 2.2 Galerie, 2.4 Requests, 2.5 Eltern-Bereich |
| **Korrektur** (X.Y.Z) | Option oder Anpassung an etwas Bestehendem, korrigierte Daten, Fehlerbehebung. | 2.2.1 Aufkleber im Querformat, 2.3.2 Fotos quadratisch, 2.5.1 Sticker und Tüten |

Weitere Regeln:
- Setzt eine Lieferung mehrere Änderungen oder Requests um, bekommt sie eine Nummer. Die größte Änderung bestimmt die Stufe.
- Jede Nachbesserung nach einer Lieferung bekommt eine eigene Korrekturnummer.
- Funktionen nur für Eltern sind höchstens eine Nebenversion, solange sich der Ablauf der Kinder nicht ändert.
- Claude schlägt bei jeder Lieferung die Nummer mit einer Zeile Begründung vor, Lazo bestätigt.

Jede Version verweist auf den Commit, mit dem sie fertig war.

| Version | Inhalt | Commit |
|---|---|---|
| [3.22](https://github.com/Lazo7/adventskiste/tree/f942a04e702acce73dbd36bc098ca2afb6dcdbae) | AR und 3D: Haus mit Stockwerken und Schneemann mit Aufbau zum Drehen, beide in AR | [`f942a04`](https://github.com/Lazo7/adventskiste/commit/f942a04e702acce73dbd36bc098ca2afb6dcdbae) |
| [3.21](https://github.com/Lazo7/adventskiste/tree/27bb3efd6eeb3398cbc262e82df4b5da4f4fc4d6) | Schnittfunktion für „Im Haus“: bis zu sechs Szenen, zurück in den Editor | [`27bb3ef`](https://github.com/Lazo7/adventskiste/commit/27bb3efd6eeb3398cbc262e82df4b5da4f4fc4d6) |
| [3.20](https://github.com/Lazo7/adventskiste/tree/b2a5e89f8f15337c7cad3a2d46a323b0c97aca81) | Ruhige Aufnahmen mit Zielhilfe und Ausgleich, Handy quer, Melde-Blatt öffnet sofort | [`b2a5e89`](https://github.com/Lazo7/adventskiste/commit/b2a5e89f8f15337c7cad3a2d46a323b0c97aca81) |
| [3.19](https://github.com/Lazo7/adventskiste/tree/8db1e6c0bea837d105f9a99548d910ceaaf322be) | Jahrgänge und neue Galerie: Übersicht, Rundherum, Im Haus mit GIFs, Story | [`8db1e6c`](https://github.com/Lazo7/adventskiste/commit/8db1e6c0bea837d105f9a99548d910ceaaf322be) |
| [3.18](https://github.com/Lazo7/adventskiste/tree/c59ddfecd80a4596b81df708b569b7b4042eb4d5) | PIN über eine Karte mit Zahlenfeld, keine zweite Abfrage in der Werkstatt | [`c59ddfe`](https://github.com/Lazo7/adventskiste/commit/c59ddfecd80a4596b81df708b569b7b4042eb4d5) |
| [3.17](https://github.com/Lazo7/adventskiste/tree/903ec07b5e5840f6d7afd117c6de3617b7d474f5) | Theme-Schnittstelle: Motive statt Schnee, Szene hinter der Startseite | [`903ec07`](https://github.com/Lazo7/adventskiste/commit/903ec07b5e5840f6d7afd117c6de3617b7d474f5) |
| [3.16](https://github.com/Lazo7/adventskiste/tree/eed18f8a92717037ab0b7bf685eb01e306b460c4) | Themes und 3D-Modelle mit eigener Nummer, ohne App-Update lieferbar; Reiter unter „Versionen“ | [`eed18f8`](https://github.com/Lazo7/adventskiste/commit/eed18f8a92717037ab0b7bf685eb01e306b460c4) |
| [3.15](https://github.com/Lazo7/adventskiste/tree/12364d4d8470e03fca3fc9dd2e215c691524eeda) | Theme-Schnittstelle: Farb-Rollen, themes.json, Hell/Dunkel | [`12364d4`](https://github.com/Lazo7/adventskiste/commit/12364d4d8470e03fca3fc9dd2e215c691524eeda) |
| [3.14.1](https://github.com/Lazo7/adventskiste/tree/3d4063f1742cde221172701754102ab7a19130b8) | Einfügen aus der Zwischenablage, Safari-Festhalten, Verschieben-Karte | [`3d4063f`](https://github.com/Lazo7/adventskiste/commit/3d4063f1742cde221172701754102ab7a19130b8) |
| [3.14](https://github.com/Lazo7/adventskiste/tree/1d3ac2e1436fa0ea9209475f8b1940d80ee7d5f5) | Request-Modus: mehrere Bilder, Werkzeuge, Farben, Layout iPad | [`1d3ac2e`](https://github.com/Lazo7/adventskiste/commit/1d3ac2e1436fa0ea9209475f8b1940d80ee7d5f5) |
| [3.13](https://github.com/Lazo7/adventskiste/tree/89ca93dd73ed0476cc9c9d563ad6c6a33418cff2) | Request-Modus | [`89ca93d`](https://github.com/Lazo7/adventskiste/commit/89ca93dd73ed0476cc9c9d563ad6c6a33418cff2) |
| [3.12](https://github.com/Lazo7/adventskiste/tree/ac14fb4ccf3d0efc9b2e4f45a9925052d275878d) | Fotos auf allen Geräten (Foto-Ablage, QR-Beitritt) | [`ac14fb4`](https://github.com/Lazo7/adventskiste/commit/ac14fb4ccf3d0efc9b2e4f45a9925052d275878d) |
| [3.11.3](https://github.com/Lazo7/adventskiste/tree/e336b2faaae08c4b8db22ac10a834ac144d50a2b) | Rahmen beim Foto, „Beutel“, Theme-Korrekturen | [`e336b2f`](https://github.com/Lazo7/adventskiste/commit/e336b2faaae08c4b8db22ac10a834ac144d50a2b) |
| [3.11.2](https://github.com/Lazo7/adventskiste/tree/3b6ebef23dfd442034cb8840048cfc7d21c6d5ed) | Kiste scannen und QR-Aufkleber gehen wieder | [`3b6ebef`](https://github.com/Lazo7/adventskiste/commit/3b6ebef23dfd442034cb8840048cfc7d21c6d5ed) |
| [3.11.1](https://github.com/Lazo7/adventskiste/tree/f55463e4b78debbc0acc9b5a9c4a1ae9564c9f6d) | Battleplan-Theme nachgebessert, iPhone quer Startseite | [`f55463e`](https://github.com/Lazo7/adventskiste/commit/f55463e4b78debbc0acc9b5a9c4a1ae9564c9f6d) |
| [3.11](https://github.com/Lazo7/adventskiste/tree/164df6fca4ffd4c069698e5ffd17300e9bf2f6af) | Themes, Battleplan-Theme (Wachsmal, Kinderhandschrift) | [`164df6f`](https://github.com/Lazo7/adventskiste/commit/164df6fca4ffd4c069698e5ffd17300e9bf2f6af) |
| [3.10](https://github.com/Lazo7/adventskiste/tree/2ac508102fee1ee1b134598b61587267ee3c7b31) | Galerie-Regler, Knopfstaffel, Symbole, Galerie quer, Zoomen | [`2ac5081`](https://github.com/Lazo7/adventskiste/commit/2ac508102fee1ee1b134598b61587267ee3c7b31) |
| [3.9.1](https://github.com/Lazo7/adventskiste/tree/c3695a4793f8af2e73fde973dbf5ed376ccfd29e) | Live-Überschrift, Abgleich, Chips, 80-%-Regel | [`c3695a4`](https://github.com/Lazo7/adventskiste/commit/c3695a4793f8af2e73fde973dbf5ed376ccfd29e) |
| [3.9](https://github.com/Lazo7/adventskiste/tree/2613516a675549ee6e855a93a6db6c0c5ddd6a82) | Tag nicht geschafft: auf morgen verschieben, Doppeltag | [`2613516`](https://github.com/Lazo7/adventskiste/commit/2613516a675549ee6e855a93a6db6c0c5ddd6a82) |
| [3.8](https://github.com/Lazo7/adventskiste/tree/b31c777b5ccf3cd9c1ee693273afb3a51120165c) | 3D-Schneemann aus Steinen mit Stimme, Heiligabend-Satz | [`b31c777`](https://github.com/Lazo7/adventskiste/commit/b31c777b5ccf3cd9c1ee693273afb3a51120165c) |
| [3.3](https://github.com/Lazo7/adventskiste/tree/d8f601a0cd7006cc16596d3dd267efdd58eab024) | Das ganze Haus in AR (Apple), Figuren, Schalter in der Werkstatt | [`d8f601a`](https://github.com/Lazo7/adventskiste/commit/d8f601a0cd7006cc16596d3dd267efdd58eab024) |
| [3.2](https://github.com/Lazo7/adventskiste/tree/5d425127fea7ae093c141b04509c0277fe32a8a0) | Beutelansicht mit 3D-Teilen, vor der Anleitung | [`5d42512`](https://github.com/Lazo7/adventskiste/commit/5d425127fea7ae093c141b04509c0277fe32a8a0) |
| [3.1.1](https://github.com/Lazo7/adventskiste/tree/33f47799e337248eca5e15e58cbb0c94cf7c8d8b) | Tag 6: Bilder zum Nummernschild | [`33f4779`](https://github.com/Lazo7/adventskiste/commit/33f47799e337248eca5e15e58cbb0c94cf7c8d8b) |
| [3.1](https://github.com/Lazo7/adventskiste/tree/d18267acfdaff330bd311b32c1f077599e1388b8) | Einstellungen-Sync über GitHub, Kamera nach 15 s aus | [`d18267a`](https://github.com/Lazo7/adventskiste/commit/d18267acfdaff330bd311b32c1f077599e1388b8) |
| [3.0](https://github.com/Lazo7/adventskiste/tree/d3c77045c0cf823197d0c819a129fe3c504256dc) | Heute-Karte, Einstellungen mit Wichtelwerkstatt, einheitliche Navigation | [`d3c7704`](https://github.com/Lazo7/adventskiste/commit/d3c77045c0cf823197d0c819a129fe3c504256dc) |
| [2.6.1](https://github.com/Lazo7/adventskiste/tree/785c622694a459bc1f8c242a819672c7d699fde7) | Kiste scannen: Zurück, Hilfe nach 20 s, Kamera aus | [`785c622`](https://github.com/Lazo7/adventskiste/commit/785c622694a459bc1f8c242a819672c7d699fde7) |
| [2.6](https://github.com/Lazo7/adventskiste/tree/f7a81d4fc4c3a77e02f8cf41517f7a0069953ea5) | Vorbereitung bestätigen, Tageswechsel, Beutelzuordnung | [`f7a81d4`](https://github.com/Lazo7/adventskiste/commit/f7a81d4fc4c3a77e02f8cf41517f7a0069953ea5) |
| [2.5.1](https://github.com/Lazo7/adventskiste/tree/4f048f4fcf6e759ca57d5704b7ba84caec186fd2) | Sticker und Tüten nach echten Daten | [`4f048f4`](https://github.com/Lazo7/adventskiste/commit/4f048f4fcf6e759ca57d5704b7ba84caec186fd2) |
| [2.5](https://github.com/Lazo7/adventskiste/tree/610728e8622a17cd8850bd0339f7b1a8cfeb8afd) | Eltern-Bereich, Einführung, Requests-Sync | [`610728e`](https://github.com/Lazo7/adventskiste/commit/610728e8622a17cd8850bd0339f7b1a8cfeb8afd) |
| [2.4](https://github.com/Lazo7/adventskiste/tree/6ad567f1f543f914f42efaf28cf6f328d32fe862) | Requests | [`6ad567f`](https://github.com/Lazo7/adventskiste/commit/6ad567f1f543f914f42efaf28cf6f328d32fe862) |
| [2.3.3](https://github.com/Lazo7/adventskiste/tree/0b3a3bba41ded36658871846573ded6455dc1791) | Geisterbild im Rahmen | [`0b3a3bb`](https://github.com/Lazo7/adventskiste/commit/0b3a3bba41ded36658871846573ded6455dc1791) |
| [2.3.2](https://github.com/Lazo7/adventskiste/tree/a7ec9c063fc75a89bd48e57dcc91800449bd7390) | Baufortschritt quadratisch und aufrecht | [`a7ec9c0`](https://github.com/Lazo7/adventskiste/commit/a7ec9c063fc75a89bd48e57dcc91800449bd7390) |
| [2.3.1](https://github.com/Lazo7/adventskiste/tree/8ac02951335c77e8ba81083202ff647811b31bbd) | Runder Kopf | [`8ac0295`](https://github.com/Lazo7/adventskiste/commit/8ac02951335c77e8ba81083202ff647811b31bbd) |
| [2.3](https://github.com/Lazo7/adventskiste/tree/231b27b40f2f0b2af85ac9de9853311e50dd7ae5) | Schneemann steht auf, zwei Animationen (voll / leer) | [`231b27b`](https://github.com/Lazo7/adventskiste/commit/231b27b40f2f0b2af85ac9de9853311e50dd7ae5) |
| [2.2.2](https://github.com/Lazo7/adventskiste/tree/9ed997db76b9d1d9c69e75dce39d252c1b32d756) | Aufkleber wahlweise hoch oder quer | [`9ed997d`](https://github.com/Lazo7/adventskiste/commit/9ed997db76b9d1d9c69e75dce39d252c1b32d756) |
| [2.2.1](https://github.com/Lazo7/adventskiste/tree/b20419c7392039dcf4b1ef290c0c38bc985f6f73) | Aufkleber im Querformat | [`b20419c`](https://github.com/Lazo7/adventskiste/commit/b20419c7392039dcf4b1ef290c0c38bc985f6f73) |
| [2.2](https://github.com/Lazo7/adventskiste/tree/cbcfc748b04c7af74cde2b4c284a0cceea3abbc2) | Galerie im Baufortschritt | [`cbcfc74`](https://github.com/Lazo7/adventskiste/commit/cbcfc748b04c7af74cde2b4c284a0cceea3abbc2) |
| [2.1](https://github.com/Lazo7/adventskiste/tree/de561a679e005c66fabeb75d74d38f9320487455) | Nächsten Tag vorbereiten, bedruckte Steine, Musik | [`de561a6`](https://github.com/Lazo7/adventskiste/commit/de561a679e005c66fabeb75d74d38f9320487455) |
| [2.0](https://github.com/Lazo7/adventskiste/tree/551c742eaee767224fe0544d45165da4f44ea0d3) | Baufortschritt | [`551c742`](https://github.com/Lazo7/adventskiste/commit/551c742eaee767224fe0544d45165da4f44ea0d3) |
| [1.5](https://github.com/Lazo7/adventskiste/tree/c098d2b53cb26d69fbd689c588a4a02bff932774) | Startseite und Versionshinweis | [`c098d2b`](https://github.com/Lazo7/adventskiste/commit/c098d2b53cb26d69fbd689c588a4a02bff932774) |
| [1.4.1](https://github.com/Lazo7/adventskiste/tree/7cc7bec5c3c3c6e1b01133efe8b079344c7f72ee) | Aufkleber unter der Animation abgedeckt | [`7cc7bec`](https://github.com/Lazo7/adventskiste/commit/7cc7bec5c3c3c6e1b01133efe8b079344c7f72ee) |
| [1.4](https://github.com/Lazo7/adventskiste/tree/af9b3782daaadeddd85b0c674af1c8a674618873) | Einstellungen, Einmessen, Erkennung, Aufkleber-PDF | [`af9b378`](https://github.com/Lazo7/adventskiste/commit/af9b3782daaadeddd85b0c674af1c8a674618873) |
| [1.3](https://github.com/Lazo7/adventskiste/tree/5b67701f60c237d7fb2fc82e6d3b437be35d0e47) | Schneemann-Deckel | [`5b67701`](https://github.com/Lazo7/adventskiste/commit/5b67701f60c237d7fb2fc82e6d3b437be35d0e47) |
| [1.2](https://github.com/Lazo7/adventskiste/tree/692eec02016fe5a13af731c830a3abb45e5f720f) | Bauanleitung im eigenen Betrachter | [`692eec0`](https://github.com/Lazo7/adventskiste/commit/692eec02016fe5a13af731c830a3abb45e5f720f) |
| [1.1.1](https://github.com/Lazo7/adventskiste/tree/0279a1f043854e27ad8a7b7893c65e11f72ebf2a) | iOS-Korrekturen | [`0279a1f`](https://github.com/Lazo7/adventskiste/commit/0279a1f043854e27ad8a7b7893c65e11f72ebf2a) |
| [1.1](https://github.com/Lazo7/adventskiste/tree/e652e4874c6f856fc1a9a67dc3c35611b3454165) | PWA, PIN | [`e652e48`](https://github.com/Lazo7/adventskiste/commit/e652e4874c6f856fc1a9a67dc3c35611b3454165) |
| [1.0](https://github.com/Lazo7/adventskiste/tree/08d88452b49fd738f1885c943b55b545981db91f) | Erste Version | [`08d8845`](https://github.com/Lazo7/adventskiste/commit/08d88452b49fd738f1885c943b55b545981db91f) |

## 2026-12-31

### Haus 2.1.1 – Halter am Dachrand an der richtigen Stelle (Modell-Lieferung, ohne App-Nummer)

Gemeldet von Lazo am 31.12.2026, [`8573a5d`](https://github.com/Lazo7/adventskiste/commit/8573a5d254b690d922fbd0a68e71876124883273).

- Die zwölf grauen Halter am Dachrand (Teil 2436c) saßen 20 Einheiten zu tief und 4 zu weit außen. Dadurch schauten sie unter dem Dach hervor und blieben auf dem Obergeschoss stehen, wenn der Dachboden abgenommen war. Jetzt sitzen sie bündig hinter den weißen Schrägen und gehen mit dem Dachboden weg.
- Ursache: Studio liefert für dieses Teil keine Form mit, das Ersatzteil aus der LDraw-Bibliothek hat einen anderen Nullpunkt.
- Neu: `tools/haus/lage.py` prüft alle 3.882 Teile darauf, ob sie in anderen stecken.
- Gilt für die 3D-Ansicht, Apple AR, Android und das Kachelbild.

### Version 3.22 – AR und 3D

Requests `mxkdsxjkar3d` und `mxars718vk07`, Freigabe Lazo 31.12.2026. Dazu Haus 2.1 und Schneemann 2.1 (gleiches Aussehen, neue Fassungen für 3D-Ansicht und AR).

- Galerie: Kachel „In 3D“ auf allen Geräten, ersetzt „Das ganze Haus – In AR auf den Tisch“. „Im Haus“ ist dadurch immer eine normale Kachel.
- 3D-Ansicht mit Umschalter „Haus / Schneemann“: ein Finger dreht, zwei Finger zoomen, Doppeltippen rein und raus, Pfeiltasten und Mausrad am Computer.
- Haus: Regler am Rand mit fünf Rasten (Ganzes Haus, Dachboden, Obergeschoss, Erdgeschoss, Keller), die Steine schweben einzeln weg.
- Schneemann: „Aufbau“ zeichnet das obere Drittel der Kiste und baut ihn darauf auf wie nach dem Scan, mit Stimme; Antippen überspringt.
- „In AR auf den Tisch“ für beide: Apple AR auf iPhone und iPad, neu Scene Viewer auf Android. Der Schneemann schaut sich um, winkt und lüpft den Hut (Schleife von 10 Sekunden).
- Das Haus öffnet nach Tag 24, bis dahin Schatten mit Schloss. Der Schalter in der Wichtelwerkstatt heißt jetzt „Haus vor Tag 24 zeigen“ und gilt je Saison.
- Request-Modus hält auch die 3D-Ansicht fest.
- Fehler werden gezeigt (kein Netz, kein WebGL 2), mit „Nochmal versuchen“.

### Haus 2.0 – 3D-Modell neu gerechnet (Modell-Lieferung, ohne App-Nummer)
<sub>31.12.2026 · Commit [`df30ff0`](https://github.com/Lazo7/adventskiste/commit/df30ff03fafb4c8a0374690287411a854a46f853)</sub>

Anlass: Request `mybphausfix1`. In Apple AR schienen Steine durch, Flächen fehlten, die Oberfläche war aufgerissen; neben den vorderen Gauben fehlten Dachsteine.

- **Löcher:** Viele Flächen standen verkehrt herum, Apple AR zeigt nur Vorderseiten. Jetzt zeigt jede Fläche nach außen.
- **Risse:** Die alte Vereinfachung der Netze ist weg, Noppen und Mauersteine sind wieder ganz und runder als vorher. Klein bleibt die Datei, weil nie Sichtbares fehlt (650.000 Dreiecke, 20 MB; vorher 450.000, 18,5 MB).
- **Dachsteine:** Die vier weißen Schrägen aus Bauschritt 468 (Beutel 20) stehen in der Studio-Datei, saßen aber 24 Einheiten zu tief und um 90° verdreht, weil Studio und LDraw für das Teil 28192 verschiedene Nullpunkte haben. Alle 331 Teilesorten abgeglichen: acht betroffen, auch die Gaubenseiten, die Räder am Transporter und eine bisher weggelassene Scheibe.
- **Figuren:** gleiche Plätze, Kleidung nach der Anleitung, Marv mit Mütze, Marley mit Bart und richtig gehaltener Schaufel. Schwarz ohne Blaustich.
- **Werkzeug:** `tools/haus/haus_bauen.py`.

### Battleplan 2.0.1 – lesbare Schrift auf Gelb (Inhalts-Lieferung, ohne App-Nummer)
<sub>31.12.2026 · Commit [`0c668c5`](https://github.com/Lazo7/adventskiste/commit/0c668c56dab74f2fcd2b7b5f3e8e27597fc75c0e)</sub>

Anlass: Lazo, 31.12.2026, 15:23. Im dunklen Battleplan stand helle Schrift auf Wachsmal-Gelb.

- Dunkle Schrift für das Schild „GIF“, den Melde-Knopf am Rand, „Fehler/Idee“ und das gewählte Werkzeug im Melde-Blatt, die Griffe am Filmstreifen; vorsorglich für alle übrigen gelben Schilder und Umschalter.
- Der helle Battleplan und die anderen Themes bleiben unverändert.

### Version 3.21 – Schnittfunktion für „Im Haus“
<sub>31.12.2026 · Commit [`27bb3ef`](https://github.com/Lazo7/adventskiste/commit/27bb3efd6eeb3398cbc262e82df4b5da4f4fc4d6)</sub>

Anlass: Request `mybjschnitt6` (31.12.2026). Nach einer Bewegung möchte man das Ergebnis als Standbild zeigen oder zwei Bewegungen aus verschiedenen Perspektiven aneinanderhängen.

- **Szenen:** Bis zu sechs, je Bewegung oder Bild. Das Plus unter dem Bild öffnet die Kamera für die nächste Szene, „Nochmal“ nimmt die gewählte neu auf; Abbrechen in der Kamera führt zurück in den Editor. Gewählte Szene nochmal antippen: Nach links, Nach rechts, Entfernen.
- **Einstellungen je Szene:** Ausschnitt, Hin und zurück, Tempo; Bild 1, 2 oder 3 Sekunden. Die Vorschau spielt die ganze Folge ab der gewählten Szene, beim Ziehen am Ausschnitt zeigt sie das Bild an der Kante.
- **Ergebnis:** Ein GIF mit harten Schnitten und einer Farbtafel je Szene. Mehrere Szenen dürfen zusammen 20 Sekunden Bewegung haben. Ein einzelnes Bild bleibt ein Foto.
- **Zurück in den Editor:** „Bearbeiten“ ersetzt „Umbenennen“ in der Großansicht. „Speichern“ ersetzt das GIF, „Abbrechen“ lässt es. Nur der Name geändert: Das GIF bleibt unberührt. Aufnahmen von vor 3.21 öffnen als eine Szene.
- **Speicher:** Szenen liegen ungeschnitten als JPEG-Einzelbilder in `ak-szenen` (rund 0,55 MB je Sekunde), gehen über `haus/szenen/` in der Foto-Ablage auf alle Geräte und sind in der Sicherung. Im Arbeitsspeicher liegen nur noch komprimierte Bilder. Nicht mehr gebrauchte Szenen werden gelöscht, auch in der Ablage.
- **Vom Gerät:** neben „Video wählen“ auch „Bild wählen“; GIFs werden als Bewegung übernommen.
- **Layout:** Bild auf dem iPhone in voller Breite (Name im Feld, Gesamtdauer oben rechts, Dauer der Szene auf dem Filmstreifen, zwei Einstellungen in einer Zeile); Handy quer Bild und Einstellungen gleich hoch; iPad quer Szenen als 3 × 2 neben dem großen Bild. Vorschläge für den Namen in einer Zeile zum Wischen.
- **Farben:** Eigene Farbtafel und feinere Zuordnung statt der von gifenc (merkte Farben nur mit 5 Bit, große dunkle Flächen wurden oliv). Gilt auch für das Rundherum-GIF.
- **Technik:** `lib/giflese.js` (eigener GIF-Leser), Offline-Cache v52, neuer Test `tools/test/schnitt.py`.

### Version 3.20 – Ruhige Aufnahmen, Handy quer, Melden ohne Warten
<sub>31.12.2026 · Commit [`b2a5e89`](https://github.com/Lazo7/adventskiste/commit/b2a5e89f8f15337c7cad3a2d46a323b0c97aca81)</sub>

Anlass: Requests `mybfd62x1yea`, `mybfa278quer`, `mybfb45ylang` (31.12.2026). Von Tag zu Tag ist das Haus schwer deckungsgleich zu treffen, bei Rundherum wackelt es; auf dem iPhone quer lagen die Knöpfe über dem Bild; das Melde-Blatt kam erst nach Sekunden.

- **Reserve:** Der Rahmen zeigt bei Foto vom Tag und Rundherum 80 % der Kamerabreite (`RAHMEN`), „Im Haus“ wie bisher alles. Die Kamera wird dafür mit 2560 × 1440 angefragt, zum Scannen weiter mit 1920 × 1080.
- **Zielhilfe:** `lib/ruhig.js` sucht markante Stellen des Hauses aus dem Foto vom Vortag im Kamerabild. Pfeil und Text nennen Richtung, Abstand oder Drehung, bei weniger als 3 % Abweichung wird der Rahmen grün. Erkennt die App das Haus nicht sicher, bleibt es beim Geisterbild. Ausgelöst wird immer von Hand.
- **Ausgleich beim Foto vom Tag:** Beim Auslösen wird das volle Kamerabild noch einmal verglichen und der Ausschnitt verschoben, gedreht und skaliert, so weit die Reserve reicht.
- **Rundherum:** Aus gemeinsamen Punkten benachbarter Bilder entsteht ein einfaches Raummodell mit der Lage jeder Aufnahme. Der Ausschnitt hält das Haus an seiner Stelle, gerade und gleich groß; reicht die Reserve nicht, folgt er den langsamen Bewegungen und gleicht nur das Wackeln aus. Passt das Modell nicht, wird mittig ausgeschnitten.
- **Handy quer:** Bild fast über die ganze Höhe, links die Textbox in derselben Höhe, rechts Umschalter, Auslöser und Knöpfe; gilt für Foto vom Tag, Rundherum und Im Haus (`max-height:520px`).
- **Foto vom Tag:** Knopfreihe wie bei Rundherum, Auslöser mittig.
- **Melden:** Das Blatt öffnet sofort, das Bild entsteht dahinter. Ausgeblendete Bereiche werden nicht mehr mitkopiert (rund 60 % schneller, in langen Listen weniger). Senden wartet, falls das Bild noch fehlt.
- **Technik:** Offline-Cache v51, neuer Test `tools/test/ruhig.py`.

## 2026-12-30

### Version 3.19 – Jahrgänge und neue Galerie
<sub>30.12.2026 · Commit [`8db1e6c`](https://github.com/Lazo7/adventskiste/commit/8db1e6c0bea837d105f9a99548d910ceaaf322be)</sub>

Anlass: Request `my7hxogcbhra` (28.12.2026). Fotos waren nur nach Tag abgelegt, im Dezember 2027 hätte jedes neue Foto das von 2026 ersetzt. Die Rundherum-Aufnahme ließ sich nach dem 24. nur über die Werkstatt nachholen.

- **Jahrgänge:** Eine Saison beginnt am 1. November. 2026 behält alle Speicher und Pfade; spätere Jahre bekommen eigene (Datenbank `ak-fotos-2027`, Listen `plist2027`, `prepared2027`, `late2027`, Ordner `2027/` in der Foto-Ablage und in der Sicherung). Umschalter in der Galerie, sobald es zwei Jahrgänge gibt.
- **Übersicht:** Die Galerie öffnet mit der Story und vier Kacheln. „Tag für Tag“ ist die bisherige Galerie; nach dem Tagesfoto öffnet sie sich direkt.
- **Rundherum:** 36 Bilder, alle 10° löst die App über den Bewegungssensor aus. Ohne Sensor oder Freigabe von Hand. Mit dem Finger drehen, als GIF teilen. Die alte Aufnahme bleibt, bis die neue fertig ist. Tag 24 ist auch ohne Rundherum geschafft.
- **Im Haus:** Plus-Kachel, frei aufnehmen oder Vorschlag wählen, Foto oder Bewegung (bis 6 Sekunden, oder Video vom Gerät), Name, Ausschnitt, Tempo, hin und zurück; umbenennen, teilen, neu aufnehmen, löschen. Speicher `ak-haus`, Abgleich über `haus/index.json` von jedem Gerät mit Schlüssel.
- **Story:** je Tag Foto, Beutel und Satz, läuft von selbst; rechts weiter, links zurück, Halten pausiert.
- **Technik:** `lib/gifenc.esm.js` (MIT), Offline-Cache v50, neuer Test `tools/test/galerie.py`.

## 2026-12-28

### Version 3.18 – PIN über eine Karte mit Zahlenfeld

Anlass: Request vom 05.12. (PIN-Abfrage ohne Eingabefeld). Bisher ein kleines Textfeld plus Handytastatur, das mitten in der Seite aufklappte.

- Karte von unten mit vier Punkten und Zifferntasten (52 px, wie die mittleren Knöpfe), in allen Themes; auf dem iPhone quer Text links, Tasten rechts. Nach der letzten Ziffer geht es ohne „OK“ weiter, eine falsche PIN zeigt rote Punkte.
- Drei Stellen: Werkstatt öffnen, „PIN ändern“ (die eigene Seite entfällt) und Einführung. Am Computer geht auch die Tastatur (Ziffern, Löschen, Esc).
- Neue PINs haben immer 4 Ziffern; eine bisherige PIN mit 5 oder 6 Ziffern gilt weiter.
- Vorbereiten, Verschieben und Zurücknehmen fragen nicht noch einmal nach der PIN; die Rückfrage beim Zurücknehmen bleibt.
- Schließt sich die Werkstatt nach 10 Minuten ohne Tippen, schließt sich auch „Nächsten Tag vorbereiten“.
- Text berichtigt: Mit eingerichtetem Sync gilt die PIN auf allen Geräten.
- Offline-Cache v49.

## 2026-12-24

### Themes 2.0 – sechs Themes stärker unterschieden (Inhalts-Lieferung, ohne App-Nummer)

Anlass: Lazo, 24.12., 07:02 („sie sollen etwas differenzierter werden“), Request `mxzzthdiff24`. Mockup „Adventskiste – Themes 2.0, stärker unterschieden (Entwurf)“, Freigabe 11:49.

- Jedes Theme hat eine eigene Karte, Knopfform, Schritte, ein eigenes Motiv, eine Szene hinter der Startseite und ein eigenes Wort für die Anleitung.
- Little Nero’s Pizza: Karton mit Markise, Wink als Lieferschild „In 24 Tagen gebaut oder Papa zahlt die Pizza!“, Lieferauto und umgefahrene Statue, „Speisekarte“.
- Paris: Luftpost mit Briefmarke, Papierflieger, Dächer mit Turm, „Reiseführer“. Polka: Akkordeon, Noten, Tourbus, „Notenbuch“.
- Noir: Filmstreifen, Filmkratzer, Stadt mit Laterne, „Drehbuch“. Maccaroni: Käse, Makkaroni, Mikrowelle und Schüssel, „Rezept“. Badezimmer: Spiegel, Seifenblasen, Ablage mit Ente, „Rasieranleitung“.
- Standard und Battleplan unverändert.

### Version 3.17 – Theme-Schnittstelle: Motive und Szene

Anlass: Die Themes 2.0 brauchen eigene fallende Motive und eine Szene; die App kannte nur Schneeflocken und Kritzelflocken.

- `themes.json`: `"schnee": "motive"` mit `motive` (Bilder je Modus, Anzahl, Größe, fallen · steigen · flackern) und `szene` (HTML hinter der Startseite, Gestaltung im `theme.css`).
- Motive werden einmal gezeichnet und zwischengespeichert, stehen bei „Bewegung reduzieren“ still, sind hinter Texten und auf Unterseiten blasser und fallen nicht über dem Kamerabild.
- Szene: eigener Platz `#szene` mit Bodenlinie `--sz-boden` (über „Einstellungen“, auf dem iPhone quer am unteren Rand).
- Offline-Cache v48.

## 2026-12-23 (abends)

### Version 3.16 – Themes und 3D-Modelle getrennt vom Code, Reiter unter „Versionen“

Anlass: Lazos Entscheidung vom 23.12., 19:40: Theme- und Modell-Lieferungen sind vom Code unabhängig, ändern die App-Version nicht und haben eigene Nummern. Mockup „Adventskiste – Nummern für Themes und Modelle 3.16 (Entwurf)“, Tafel A2, Freigabe 19:50.

- „Versionen“: Umschalter Verlauf · Themes · Modelle; in den beiden neuen Reitern Name vorne, Nummer rechts.
- Listen `themes/themes.json` und `modelle/modelle.json` mit Nummer und Dateien je Eintrag. Die App holt neue Fassungen selbst und speichert sie offline in einem eigenen Speicher (`ak-inhalt`); fehlt eine Datei, bleibt die bisherige Fassung.
- Umgezogen: Schneemann samt Tonspuren nach `modelle/schneemann/`, Haus nach `modelle/haus/`, `bp-theme.js` in den Theme-Ordner.
- Anleitungen: `themes/LIESMICH.md`, `modelle/LIESMICH.md`.

### Version 3.15 – Theme-Schnittstelle: Farb-Rollen, themes.json, Hell/Dunkel
<sub>Commit [`12364d4`](https://github.com/Lazo7/adventskiste/commit/12364d4d8470e03fca3fc9dd2e215c691524eeda)</sub>

Anlass: Lazos Wunsch vom 23.12. nach weiteren Themes (Noir, Maccaroni, Badezimmer) mit eigenem Wink, Request „Dark & Light Mode für alle Themes“ (`mxwg9puwyxuc`) und seine Frage, Themes extern einzubinden (wie die Tonspuren des Schneemanns). Lazo 19:11: „saubere Lösungen sind immer zu suchen … ich plane weitere Themes und will daher die Schnittstelle“; Freigabe 19:13. Entschieden (einzeln): „Hell oder dunkel“ steht nach dem Update auf „Wie Gerät“ und gilt je Gerät. Vorschläge auf der Design-Fläche „Adventskiste – Themes Noir, Maccaroni, Badezimmer, Hell/Dunkel 3.15 (Entwurf)“.

- **Farb-Rollen:** Der Stil der App nennt Farben nach ihrer Aufgabe (`--c-ink`, `--c-gold`, `--c-bg` …, 22 Rollen, Tabelle in `themes/LIESMICH.md`). Einmaliger Umbau mit `tools/farbrollen.py`; Standard dunkel ist danach pixelgleich (Bildvergleich auf zehn Bildschirmen).
- **themes/themes.json:** Liste der Themes mit Name, Ordner, Version, Modi, Tagen für „Automatisch“, Kopf-Elementen (Wink, Deko), Beschriftungen, Skripten und Schnee-Art. Die App lädt sie beim Start aus dem Netz und merkt sie sich; ein neues Theme braucht keinen App-Code. Anleitung und Vorlage: `themes/LIESMICH.md`.
- **Hell oder dunkel:** neue Zeile in Einstellungen → Aussehen (Wie Gerät · Hell · Dunkel), je Gerät (`ak-mode`, nicht abgeglichen). „Wie Gerät“ folgt der Einstellung von iPhone und iPad, auch beim Umschalten im Betrieb. Statusleiste und Schnee passen sich an.
- **Standard hell** („Schneetag“): heller Winterhimmel, dunkle Schrift, Überschriften in dunklerem Gold, blaugrauer Schnee.
- **Battleplan 2.0:** auf Rollen umgezogen (pixelgleich zu vorher), dazu dunkel „Taschenlampe“: Kreide auf dunklem Karopapier, Wachsmal-Farben bleiben, Formen mit Kreide (zweite Farbpalette in `lib/bp-theme.js`, `BP.refresh()` beim Moduswechsel). `build_theme.py` und `theme_extra.css` entfallen, alles steht in `themes/battleplan/theme.css`.
- **Request-Modus:** html2canvas versteht `color(srgb …)`, die Form, in der Browser die neuen Rollen-Farben ausgeben (sonst ließ sich keine Ansicht mehr festhalten); Änderung im Code markiert, Hinweis in der Lizenzdatei.
- **Getestet** lokal in Chrome (iPhone hoch): Standard dunkel und Battleplan hell vorher/nachher pixelgleich (außer der neuen Zeile), Standard hell, Battleplan dunkel, Theme- und Moduswechsel im Betrieb, „Wie Gerät“ beim Umschalten des Geräts, Automatisch an Tag 19, Liste aus dem Netz, Request-Modus in hell und dunkel (Festhalten, Senden, Safari-Sperre nachgestellt); keine Skriptfehler. Offline-Cache v46. **Nicht prüfbar:** Safari auf echtem Gerät (Farbmischung `color-mix` braucht iOS 16.2+), echter Dunkelmodus-Wechsel am iPhone.

## 2026-12-23

### Version 3.14.1 – Einfügen aus der Zwischenablage, Safari-Festhalten, Verschieben-Karte
<sub>Commit [`3d4063f`](https://github.com/Lazo7/adventskiste/commit/3d4063f1742cde221172701754102ab7a19130b8)</sub>

Anlass: Meldungen aus dem Request-Modus vom 22.12., 21:07 und 23.12., 02:46 (Requests `mxz5f4i31euc`, `mxzha657d7yb`, `mxzha657etdob`, `mxzha6573fu4c`) und Lazos Vorschlag vom 23.12., 02:57, Screenshots über die Zwischenablage einzufügen. Freigabe 23.12., 02:58.

- **Einfügen:** Ein leerer Bildplatz bietet zuerst „Einfügen“ (dann „Folgeansicht“, „Bild“). Die App holt ein Bild aus der Zwischenablage, etwa einen iOS-Screenshot nach „Fertig“ → „Kopieren und löschen“ – nichts landet im Fotoalbum. Safari fragt dabei jedes Mal mit der Blase „Einfügen“. Auch lange ins Textfeld drücken → „Einfügen“ legt ein Bild in den nächsten freien Platz.
- **Festhalten in Safari:** Befund aus der Meldung vom 23.12.: Safari sperrt das Auslesen der festgehaltenen Ansicht (`SecurityError`), 3.14 schickte die Meldung ohne dieses Bild. Neu: Gleich nach dem Festhalten prüft die App, ob das Bild lesbar ist; sonst hält sie die Ansicht vereinfacht noch einmal fest (Stufe 1 ohne Hintergrundbilder und gezeichnete Theme-Formen, Stufe 2 auch ohne Bilder und Symbole) und sagt das im Blatt, mit dem Weg über „Einfügen“. Die Meldung schreibt mit, welche Stufe geklappt hat (`festhalten`, `vereinfacht`).
- **Hinweis nach dem Senden:** nennt fehlende Bilder („Bild 1 fehlt – Safari hat es gesperrt. Text und übrige Bilder sind angekommen.“).
- **Battleplan:** Rahmen des gewählten Bildplatzes gelb mit Bleistiftkontur statt braun.
- **Nächsten Tag vorbereiten:** „Auf morgen verschieben“ nur für Tage, die noch nicht gebaut sind (`lateOpenToday()`); fehlt nur das Foto, erinnert die App nach dem nächsten Scan daran (seit 3.5).
- **Theme nach Updates:** Befund aus der Meldung vom 22.12.: Beim ersten Start nach dem Update kam die neue Seite mit der alten Theme-Datei aus dem Offline-Speicher (Blatt dunkelblau, Knöpfe braun). Neu: `theme.css` und `bp-theme.js` mit Version in der Adresse (`?v=3.14.1`, `window.AKV`), `sw.js` holt solche Dateien aus dem Netz und nimmt offline die Kopie aus dem Cache.
- Melde-Blatt auf dem iPhone: Mit Hinweis wird das Bild etwas kleiner, reicht der Platz nicht, scrollt das Blatt (vorher lag die Kontextzeile unter den Knöpfen).
- **Getestet** lokal in Chrome (iPhone hoch, iPad quer), beide Themes: Einfügen aus der Zwischenablage (Bild, nur Text), Sperre nachgestellt (Stufe 0 gesperrt → Stufe 1, alle Stufen gesperrt → Hinweis), Senden mit Stufe und fehlendem Bild, Verschieben-Regel (gebaut/nicht gebaut), Theme-Adresse; 3.14-Tests und Scan erneut; keine Skriptfehler. Offline-Cache v45. **Nicht prüfbar:** Safari auf echtem Gerät (welche Stufe dort klappt, die Blase „Einfügen“).

## 2026-12-22

### Version 3.14 – Request-Modus: mehrere Bilder, Werkzeuge, Layout iPad
<sub>Commit [`1d3ac2e`](https://github.com/Lazo7/adventskiste/commit/1d3ac2e1436fa0ea9209475f8b1940d80ee7d5f5)</sub>

Anlass: Lazos Test von 3.13 am 22.12. abends auf iPhone und iPad (Requests `mxy5yfzt7x7o`, `mxy3ffg2z786`, `mxy6irgujy80`, `mxy42u64j6pg`, `mxyndqqbct1e`). Mockup „Adventskiste – Request-Modus 3.14 (Entwurf)“ in vier Runden abgestimmt und am 22.12. freigegeben. Auf Lazos Wunsch keine 3.13.1: Die Funktion ist neu, es fällt nichts aus.

- **Requests-Seite:** oben in der Zeile von „‹ Versionen“ die runden Knöpfe Sync (zwei drehende Pfeile, um 45° nach links gekippt) und Zahnrad; das Zahnrad öffnet die eigene Seite „Request-Modus“ mit den Gruppen „Request-Modus“ und „Wartet auf Abholung“.
- **Bilder:** fünf Plätze über dem Bild. Ein leerer Platz bietet „Folgeansicht“ (Blatt geht zu, zur nächsten Ansicht wechseln, gelben Melde-Knopf antippen) oder „Bild“ (Foto, Album oder Datei). Das gewählte Bild noch einmal antippen: „Bild entfernen“.
- **Werkzeuge:** Stift, Rechteck, Pfeil, Nummer, Schwärzen, Radierer, Zurück, Leeren; Farben Rot, Orange, Cyan, Lila rechts untereinander; Stärke fein und dick; Fehler/Idee untereinander im Werkzeugblock. Vollbild zum Markieren über die Ecke des Bilds, mit Blättern zwischen den Bildern.
- **Text:** Die erste Markierung einer Farbe auf einem Bild schreibt „Bild 1 · Rot:“ in den Text, jede Nummer „Bild 1 · Cyan ①:“. Wird die Markierung entfernt und steht hinter der Zeile nichts, verschwindet sie wieder. Schwärzen schreibt nichts.
- **Aufteilung:** iPhone hoch Bild | Werkzeugblock, darunter Text; iPad quer als Karte mittig Bild quer | Werkzeugblock | Text, darunter Bildplätze und Knöpfe; iPad hoch wie iPhone als Karte mittig. Knöpfe überall 44 px, der Block verteilt sich über die Bildhöhe.
- **Senden:** Fehler beim Vorbereiten werden angezeigt (vorher blieb das Blatt stumm stehen). Lässt sich ein Bild nicht lesen, geht die Meldung ohne dieses Bild raus, der Grund steht in der Meldung (`fehler`). Bilder liegen als Text in der Warteschlange; klappt die Warteschlange nicht, wird direkt gesendet. Ablage: `meldungen/<id>-1.jpg … -5.jpg` und zuletzt `meldungen/<id>.json` (`format: 2`, `bilder` mit Ansicht und Zahl der Markierungen).
- **Getestet** lokal in Chrome (iPhone hoch, iPad quer und hoch), beide Themes, mit nachgebildeter GitHub-Schnittstelle: Zahnrad-Seite, alle Werkzeuge, Textzeilen mit Radierer und Zurück, Folgeansicht, Bild aus Datei, Vollbild, Senden mit drei Bildern, Fehlerfall „Bild nicht lesbar“ (wie vermutlich in Safari); Scan und Foto-Ablage erneut; keine Skriptfehler. Offline-Cache v44. **Nicht prüfbar:** Safari auf echtem iPhone/iPad (ob der Sende-Fehler damit wirklich weg ist, zeigt Lazos Test), echte GitHub-Schnittstelle.
- Eigene Festlegungen: Bild entfernen über erneutes Antippen; Folgeansicht mit pulsierendem Melde-Knopf und Hinweis oben (Antippen des Hinweises: zurück ohne neues Bild); im Vollbild ohne „Leeren“ (wie im Mockup).

## 2026-12-21

### Version 3.13 – Request-Modus
<sub>Commit [`89ca93d`](https://github.com/Lazo7/adventskiste/commit/89ca93dd73ed0476cc9c9d563ad6c6a33418cff2)</sub>

Anlass: Lazos Wunsch vom 20.12. (Request `mxt0reqmode`): Bugs und Ideen sofort aus der App melden statt sie zu vergessen. Fragen am 20. und 21.12. einzeln entschieden, Mockup „Adventskiste – Request-Modus 3.13 (Entwurf)“ am 21.12. freigegeben, „3.13 live“ um 23:45.

- **Einstellungen:** Requests → Gruppe „Request-Modus“ (Hauptschalter, „Knopf am Rand“, „Zweimal schütteln“, „Zwei Finger lange drücken“, einzeln schaltbar), gilt für alle Geräte (Sync `reqmode`); Gruppe „Wartet auf Abholung“ mit Anzahl und Alter.
- **Auslöser:** gelber Knopf rechts am Rand (hoch und runter verschiebbar, Lage je Gerät); Schütteln über die Bewegungssensoren (iOS fragt einmal nach „Bewegung und Ausrichtung“, auf anderen Geräten beim nächsten Tipp); zwei Finger 0,9 s still halten – nicht in Kamera, Anleitung und Großansicht.
- **Melde-Blatt:** festgehaltene Ansicht (html2canvas, MIT, `lib/html2canvas.min.js`), Stelle mit dem Finger einkreisen (Zurück nimmt den letzten Strich), „Foto“ hängt bis zu drei Bilder aus den Fotos an, Fehler/Idee, Text, Kontextzeile. Hinweis, wenn Kamerabild oder 3D-Schneemann im Bild fehlen.
- **Senden:** Bild, Anhänge und zuletzt `meldungen/<id>.json` ins private Repo `adventskiste-requests`; ohne Netz oder Schlüssel Warteschlange auf dem Gerät (IndexedDB `misc`), geht beim nächsten Netz raus. Hinweis oben: „Gesendet“ bzw. „Gespeichert – noch nicht gesendet“.
- **Aufräumen:** Die App löscht Meldungen, die nach 14 Tagen nicht abgeholt sind (höchstens einmal am Tag). Claude holt auf Zuruf und wöchentlich ab, trägt als Request ein und setzt den Verlauf des Repos neu auf.
- **Getestet** lokal in Chrome (iPhone hoch) mit nachgebildeter GitHub-Schnittstelle: Einschalten, Knopf, Einkreisen, Senden, offline und Nachsenden, Abgleich der Einstellung auf ein zweites Gerät, Zwei-Finger-Langdruck (Touch-Ereignisse), Löschen nach 14 Tagen; beide Themes; 3.12-Tests und Scan erneut; keine Skriptfehler. Offline-Cache v43. **Nicht prüfbar:** Schütteln auf echtem Gerät, echte GitHub-Schnittstelle, Bildtreue des Nachbaus in Safari.
- Abweichung vom Mockup: Kein eigener „Stift“-Knopf – auf dem Bild wird immer gezeichnet, „Zurück“ nimmt den letzten Strich.
- **Bekannter Fehler** (Lazo, 22.12.): „Senden“ geht auf iPhone und iPad nicht, „Abbrechen“ schon – behoben in 3.14 (keine eigene Korrektur, auf Lazos Wunsch).

### Version 3.12 – Fotos auf allen Geräten
<sub>Commit [`ac14fb4`](https://github.com/Lazo7/adventskiste/commit/ac14fb4ccf3d0efc9b2e4f45a9925052d275878d)</sub>

Anlass: Konzept „Sitzung und Sync“ vom 19.12. (Request `mxdpju4xkq0m`), erster Teil. Lazo hat 3.12 am 21.12. abends gewählt; drei offene Punkte einzeln entschieden; Mockup „Adventskiste – Fotos auf allen Geräten 3.12 (Entwurf)“ freigegeben (23:08).

- **Foto-Ablage:** privates Repo `adventskiste-fotos`, Tagesfotos als `tag-NN/vorne.jpg`, `hinten.jpg`, `rund-NN.jpg`, Inhaltsverzeichnis `index.json` (Aufnahmezeit, Hersteller, Größe, sha, hochgeladen von). Gleicher Schlüssel wie Requests und Einstellungen.
- **Hochladen:** nur das führende Gerät; das erste Mal per Knopf „Fotos hochladen · Tag 1–21“ in „Geräte und Fotos“ mit Fortschrittsbalken, danach jedes neue oder geänderte (auch gedrehte) Tagesfoto von selbst. Inhaltsverzeichnis alle 5 Fotos und am Ende; abgebrochene Uploads gehen beim nächsten Öffnen weiter. Verschobene Fotos fallen aus dem Inhaltsverzeichnis.
- **Holen:** jedes Gerät mit Schlüssel nach jedem Einstellungs-Abgleich (Öffnen, Zurückkommen, 5 Minuten jede Minute, Aktionen); Regeln wie beim Import aus 3.7 – Foto des führenden Geräts wird gezeigt, ein eigenes bleibt als Zweitfoto, ein älteres Foto desselben Geräts wird Vorversion. Galerie und Heute-Karte zeigen die Fotos ohne Import.
- **Stand** nur in der Wichtelwerkstatt (Gruppe „Foto-Ablage“): x von y, lädt hoch / holt Fotos mit Balken, „Alles abgeglichen · vor 2 Min.“, offline (wartende Fotos), kein Zugriff (mit Weg und „Nochmal versuchen“), Schlüssel fehlt.
- **Gerät hinzufügen:** Gruppe „Geräte“ → QR-Code mit Schlüssel und Gerätenamen, 2 Minuten sichtbar (nur bei offener Wichtelwerkstatt). Neues Gerät: „Sync mit GitHub“ → „Diesem Gerät beitreten“ → „QR-Code scannen“ (eigene Kameraansicht, endet beim Verlassen); danach Abgleich, Fotos holen und Frage nach dem Gerätenamen. Eintippen bleibt als Ausweg.
- **Getestet** lokal in Chrome (iPhone hoch) mit nachgebildeter GitHub-Schnittstelle und drei Geräten: Erst-Upload, Holen mit eigenem Foto als Zweitfoto, Neu-Foto auf dem führenden Gerät → Vorversion auf dem anderen, Beitritt per QR (Kamera mit eingespieltem Code), kein Zugriff; beide Themes; keine Skriptfehler. Offline-Cache v42. **Nicht prüfbar:** echte GitHub-Schnittstelle mit dem privaten Repo, echte Kamera beim QR-Scan, schlechtes Netz.
- Abweichung vom Mockup: Die Zeile „iPad · holt Fotos · vor 1 Std.“ unter „Geräte“ fehlt noch – dafür müsste jedes Gerät seinen Stand in `settings.json` schreiben; kommt mit 3.13 („zuletzt auf …“).

## 2026-12-20

### Version 3.11.3 – Rahmen beim Foto, „Beutel“, Theme-Korrekturen
<sub>Commit [`e336b2f`](https://github.com/Lazo7/adventskiste/commit/e336b2faaae08c4b8db22ac10a834ac144d50a2b)</sub>

Anlass: Lazos Bug-Sammlung vom 20.12. abends (Screenshots Kamera Tag 19, Vorbereitung Tag 20, Einstellungen, Galerie). Punkte einzeln entschieden. Requests `mxt0camrahm`, `mxt0tuete20`, `mxt0schalter`, `mxt0arknopf`, `mxt0themetx`.

- **Foto vom Tag:** Das Kamerabild wird auf den Rahmen beschnitten (`clip-path` in `layoutShot()`), außen ist nur noch der Hintergrund zu sehen (vorher seit 3.4 Kamerabild zu 62 % abgedunkelt). Bis das Bild seine Größe kennt, bleibt es unsichtbar.
- **Begriff „Beutel“** überall statt „Tüte“ (Beutelansicht, Vorbereitung, Beutelzuordnung, Rückfrage „Anzahl anpassen?“, Einführung, Vorlesetexte). Hinweis „Erst bestätigen, wenn der Beutel in der Kiste liegt“ bzw. „… die Beutel … liegen“ je nach Anzahl.
- **Battleplan-Theme:** Beutelbild live gezeichnet (Rolle `bag` in `lib/bp-theme.js`: Umriss wie `beutel.svg`, Bleistiftkontur, graue Schraffur, gezackte Nähte, angedeutete Steine). Schalter ohne den 2-px-Rand der Eingabefelder (schob den Knopf nach rechts unten, „an“ blieb papierweiß); aus = Papier mit Kontur, an = grün schraffiert. Kreis im AR-Knopf 48 px, ganz innerhalb der Kontur.
- **Einstellungen → Theme:** Unterzeile nur bei „Automatisch“: „Battleplan an Tag 19, sonst Standard“.
- **Getestet** lokal in Chrome (iPhone hoch), beide Themes: Kamera mit simuliertem Hoch- und Querformat (außen nichts mehr sichtbar), Vorbereitung Tag 20/21 (×3), Schalter an/aus, AR-Knopf, Theme-Zeile; keine Skriptfehler. Offline-Cache v41. Nicht prüfbar: echte Kamera auf iPhone/iPad.
- Geprüft, ohne Änderung: Geisterbild liegt genau im Rahmen (gleicher Zuschnitt wie das Live-Bild); abgeschnittene Theme-Zeile (Screenshot vom 19.12., 17:00) war schon mit 3.11.1 behoben.

### Version 3.11.2 – Kiste scannen geht wieder (Bugfix)
<sub>Commit [`3b6ebef`](https://github.com/Lazo7/adventskiste/commit/3b6ebef23dfd442034cb8840048cfc7d21c6d5ed)</sub>

Anlass: Lazos Meldung vom 20.12. abends – auf iPhone und iPad meldet „Kiste scannen“ „Die Kamera startet nicht“; das Live-Bild blitzt kurz auf, das rote Kamerasymbol bleibt. „Foto vom Tag“ funktioniert, beide Themes betroffen. Request `mxt0scan3112`.

- **Befund:** 3.11 hat für das Battleplan-Theme eine zweite Funktion `loadScript(src)` eingebaut. Sie hieß wie der bestehende Lader `loadScript(srcs)` (Liste mit Ersatzadresse) und hat ihn im selben Block überschrieben. `loadJsQR()` übergab seine Liste damit als eine einzige Adresse (`lib/jsQR.js,https://…`) → 404 → `startCam()` brach nach dem Kamerastart ab → Fehlerkarte, Kamera blieb 15 s offen. Gleiche Ursache: QR-Aufkleber (`qrcode.js`) luden nicht. Die Anleitung (PDF) lief zufällig weiter (Liste mit nur einem Eintrag).
- **Lösung:** zweite Funktion entfernt; das Theme lädt `rough.js` und `bp-theme.js` über den gemeinsamen Lader.
- **Getestet** lokal in Chrome (iPhone hoch) mit simulierter Kamera: vorher Fehlerkarte und 404 auf `jsQR.js`, nachher Scan läuft, jsQR geladen; Battleplan-Theme lädt seine Skripte; keine Skriptfehler. Offline-Cache v40. Nicht prüfbar: echte Kamera auf iPhone/iPad.

## 2026-12-19

### Version 3.11.1 – Battleplan-Theme nachgebessert
<sub>Commit [`f55463e`](https://github.com/Lazo7/adventskiste/commit/f55463e4b78debbc0acc9b5a9c4a1ae9564c9f6d)</sub>

Anlass: Lazos Screenshots vom 19.12. abends (iPad Galerie quer, iPhone Einstellungen). Punkte einzeln entschieden. Request `mxs3bp311fix`.

- **Listenzeilen:** im Theme 8 px Innenabstand oben und unten; zweizeilige Zeilen stoßen nicht mehr an Trennlinie oder Kartenrand. Trennlinien enden 12 px vor dem rechten Rand.
- **Formen:** Füllung liegt 3 px innerhalb der Kontur, Schraffur wird an der Form abgeschnitten (clipPath). Nebenweg (Zurück, Werkstatt abschließen) heller und weiter schraffiert, bei Klein nur angedeutet, mit Papier darunter.
- **Flocken** nur noch hinter Karten und Knöpfen sichtbar (Nebenwege mit Papierfüllung, Kartenkorn dichter).
- **Galerie:** Vorne/Hinten (auch Rundherum und Geräte-Umschalter) gezeichnet, gewählte Seite gelb; Fotorahmen als Bleistiftkontur über der Fotokante; Schild „Tag · Beutel“ als Papierkarte; Pfeile auf dem Foto mit einfacher Kontur; AR-Karte mit gezeichnetem Kreis (`themes/battleplan/ar-symbol.svg`, Quick Look unverändert).
- **Statusleiste** im Theme in der mittleren Papierfarbe `#E6E2D2` (den Streifen selbst zeichnet iOS).
- **iPhone quer (beide Themes):** Die Startseite scrollt, „Einstellungen“ steht unter der Heute-Karte statt darüber.
- Getestet lokal in Chrome (iPhone hoch und quer, iPad quer), beide Themes; keine Skriptfehler. Offline-Cache v39. Nicht prüfbar: echtes iPhone/iPad, Galerie mit echten Fotos (Schild, Pfeile, AR-Karte in Safari).

### Version 3.11 – Themes, erstes Theme „Battleplan“
<sub>Commit [`164df6f`](https://github.com/Lazo7/adventskiste/commit/164df6fca4ffd4c069698e5ffd17300e9bf2f6af)</sub>

Anlass: Lazos Wunsch vom 19.12. – heute ist Beutel 19 dran, Kevins Schlachtplan auf dem Dachboden. Die App bekommt Themes, das erste im Stil einer Kinderzeichnung mit Wachsmal- bzw. Buntstift. Request `mxs3bp311thm`. Mockup „Adventskiste – Battleplan-Theme 3.11 (Entwurf)“, Freigabe 19.12. („Los“).

- **Theme wählen:** Wichtelwerkstatt → Aussehen → Theme: Automatisch (an Tag 19 Battleplan, sonst Standard), Standard oder Battleplan. Mit GitHub abgeglichen (`theme`, `ak-theme`). Das Theme wird schon beim Laden gesetzt (kein Aufblitzen) und lädt seine Dateien nur, wenn es an ist.
- **Battleplan:** kariertes Papier, Kinderhandschrift Patrick Hand für alles, Knöpfe, Karten, Listen und Regler live wie mit Wachsmalstift gezeichnet (Rough.js, `lib/bp-theme.js`): krakelige Bleistiftkontur, Schraffur als Füllung, Wachskorn als Maske. Rollen wie im Standard: Hauptaktion rot mit gelber Kritzellinie statt Leuchten, Nebenaktion gelb, Nebenweg grau schraffiert, Stufe Groß mit doppelter Kontur. Regler behalten ihre Farbe (Richtung), dazu Schraffur und Kontur.
- **Startseite:** „Adventskiste“ rot mit Unterstrich, „mit BATTLEPLAN“ schräg darunter, Sterne und Schneeflocke; der Schnee fällt als wenige blaue Kritzelflocken (bei „Bewegung reduzieren“ stehen sie).
- **Wink:** Die Knöpfe zur Anleitung heißen im Theme „Battleplan“ (Beutelansicht, Scan-Karte, am Doppeltag „Battleplan 16“); „Alle Anleitungen“ in der Werkstatt bleibt.
- Kamerabild, Lichterkette, 2D- und 3D-Schneemann, PDF-Seiten und Fotos bleiben unverändert; über der Kamera bleibt der Schnee weiß.
- Technik: `themes/battleplan/theme.css` wird mit `build_theme.py` aus dem Stil von `index.html` erzeugt (Farben automatisch) plus `theme_extra.css` (Formen, Schrift, Korn, Startseite). Neue Dateien zusammen ca. 130 KB, im Offline-Cache.
- Getestet lokal in Chrome (iPhone hoch und quer, iPad quer), beide Themes: Startseite, Einstellungen mit offener Werkstatt, Beutelansicht, Vorbereitung, Galerie mit Foto-Regler, Scan-Karte ohne Kamera, Rückfrage, Einführung, Anleitung; Automatisch/Standard/Battleplan und Umschalten ohne Neuladen; keine Skriptfehler. Offline-Cache v38. Nicht prüfbar: echtes iPhone/iPad (Safari-Masken, Schrift), echte Kamera, Abgleich zweier Geräte.
- Bekannt (schon vorher so): Auf dem iPhone quer überdeckt „Einstellungen“ unten die Heute-Karte.

### Version 3.10 – Galerie-Regler, Knopfstaffel, Symbole, Galerie quer, Zoomen
<sub>Commit [`2ac5081`](https://github.com/Lazo7/adventskiste/commit/2ac508102fee1ee1b134598b61587267ee3c7b31)</sub>

Anlass: Lazos Meldung vom 18.12. abends – auf dem nicht führenden Gerät ist der Foto-Knopf in der Galerie nicht mit dem Schloss gesperrt. In der Abstimmung (18./19.12., einzeln) zur Nebenversion erweitert. Request `mxs1gal310lk`. Mockup „Adventskiste – Design 3.10 (Entwurf)“, Freigabe 19.12. („ready to code“).

- **Galerie-Regler:** Auf einem Gerät, das nicht führend fotografiert, sind „Heute/Tag N (neu) fotografieren“ und „Neu fotografieren“ in der Großansicht Schieberegler mit Schloss – rot mit Ring, wenn ein Foto fehlt, sonst hell durchsichtig; Rot bzw. Durchsichtig → Grau → Grün wie auf der Heute-Karte.
- **Knopfstaffel für die ganze App:** Groß 64 px mit weißem 3-px-Rahmen (Schritte des Tages, Tagesfoto, alle Regler; rote Hauptaktion leuchtet zusätzlich), Mittel 52 px (Nebenaktionen, Rückfragen), Klein 44 px (Zurück, Umschalter Vorne/Hinten, Pfeile, Listenknöpfe). Stufe nach Funktion, nicht nach Farbe. **Reihenregel:** Stehen Knöpfe in einer Reihe, gilt für alle die höchste Stufe (Einführung, Namensdialog, Großansicht, Fotoaufnahme).
- **Symbole:** ‹ › − + × und Drehen sind gezeichnete Symbole (Linie 2,4, runde Enden, mittig auf der Knopfmitte) statt Schriftzeichen; Drehen mit Pfeil oben und Spitze im Spalt.
- **Runde Symbolknöpfe** sehen aus wie der Knopf im Regler: Rahmen 4 px, weißer Kreis, Symbol Nachtblau (Galerie-Pfeile, Kamera-Symbol, Schließen, Tüten −/+, Leiste der Anleitung, Request löschen).
- **AR-Knopf:** „Das ganze Haus“ ist eine Kapsel wie der Foto-Regler (64 px, weißer Rahmen) mit neuem Symbol: Haus isometrisch auf einer Fläche (`assets/3d/ar-knopf.svg`).
- **Galerie quer:** oben Zurück · Galerie · Vorne/Hinten in einer Zeile, darunter Tagesfoto links und Sequenz rechts, darunter Foto-Regler und AR-Knopf. iPad: Tagesfoto quadratisch (bis 624 px); iPhone quer: zwei gleich breite Spalten, das Tagesfoto oben/unten angeschnitten.
- **Großansicht:** Leiste unten, Foto mittig im freien Raum darüber; Drehen als runder Knopf links, der Regler bzw. „Neu fotografieren“ füllt den Rest. Zwei Finger zoomen an der Stelle (bis 3-fach), Doppeltippen vergrößert 2-fach und wieder zurück, gezoomt verschiebt ein Finger das Bild und das Foto nutzt den ganzen Bildschirm (Leiste, Pfeile und X blenden aus); einmal tippen blendet sie ein/aus; Wischen blättert nur bei normaler Größe.
- **Anleitung:** Doppeltippen vergrößert an der angetippten Stelle und wieder zurück (Pinchen und Tippen für die Leiste wie bisher).
- Getestet lokal in Chrome (iPhone hoch und quer, iPad hoch und quer) mit eingespielten Fotos und simuliertem nicht führendem Gerät: Galerie-Regler, Großansicht mit Doppeltippen, Pinchen (Touch-Ereignisse), einmal Tippen, Wischen, Anleitung mit Doppeltippen und Leiste, Einführung, Rückfrage, Namensdialog, Beutelansicht; keine Skriptfehler. Offline-Cache v37. Nicht prüfbar: echtes iPhone/iPad (Gesten in Safari, AR Quick Look mit neuem Knopfbild), echte Kamera.

## 2026-12-18

### Version 3.9.1 – Überschrift mit Live-Stand, Chips nach der Vorbereitung, 80-%-Regel
<sub>Commit [`c3695a4`](https://github.com/Lazo7/adventskiste/commit/c3695a4793f8af2e73fde973dbf5ed376ccfd29e)</sub>

Aus Lazos Screenshots vom 17.12. (iPhone 00:10, iPad 23:14 und Heute-Karte, handschriftlich). Requests `mxpb1chip917`, `mxqlivetx17a`, `mxqlcenter18`, `mxqlzeile80p`. Mockup „Adventskiste – 80-%-Regel 3.9.1 (Entwurf)“, Freigabe 18.12.

- **Heute-Karte:** Die Überschrift richtet sich nach dem Schritt: Scannen „Beutel 17“ (Doppeltag „Beutel 16 und 17“), Bauen „Beutel 17 bauen“ (zweiter Tag „Tag 16 ist fertig! Weiter mit Beutel 17“), Foto „Beutel 17 ist gebaut! Weiter mit dem Foto“, fertig „Geschafft!“. Vorher blieb „Weiter mit Beutel 17“ stehen, auch wenn nur noch das Foto fehlte.
- **Abgleich:** Die Startseite gleicht sich nach dem Öffnen (und beim Zurückkommen auf die Startseite) 5 Minuten lang jede Minute mit GitHub ab, danach nur noch bei Aktionen. So kommt „gebaut“ vom iPad schneller beim führenden Foto-Gerät an.
- **Vorbereitung:** Nach „Vorbereitung abgeschlossen“ steht unter allen Tüten „✓ liegt schon drin“ und „Alle Tüten liegen schon in der Kiste.“ (einzelner Tag: „3 Tüten mit der Nummer 18 liegen schon in der Kiste.“); die Ansicht wechselt sofort, Zurücksetzen per Regler stellt „dazulegen“ wieder her. Hinweistext „Die Kiste für Tag 16 + 17 ist gepackt“.
- **Hinweis mittig:** „An diesem Tag gibt es keine Sticker und keine bedruckten Steine.“ steht mittig in Höhe und Breite.
- **80-%-Regel (neu in der Designrichtlinie):** Text in Boxen, Chips und Schiebereglern nimmt höchstens 80 % der Breite ein, sonst ausgewogen mehrzeilig. Der feste Umbruch in „Vorbereitung abgeschlossen“ entfällt (iPad quer jetzt einzeilig).
- Getestet lokal in Chrome (iPhone hoch, iPad quer) mit festgestellter Uhrzeit: Überschriften in allen Schritten (einfacher Tag und Doppeltag), Chips vor/nach Bestätigen und nach Zurücksetzen, Abgleich-Takt (5 × in 5 Minuten, danach keiner), Hinweis mittig; keine Skriptfehler. Nicht prüfbar: echter Abgleich zweier Geräte. Offline-Cache v36.

## 2026-12-17

### Version 3.9 – Tag nicht geschafft
<sub>Commit [`2613516`](https://github.com/Lazo7/adventskiste/commit/2613516a675549ee6e855a93a6db6c0c5ddd6a82)</sub>

Aus Lazos Wunsch vom 16.12. (Tag 16 wurde nicht gebaut). Mockup „Adventskiste – Tag nicht geschafft 3.9 (Entwurf)“ freigegeben am 16.12.

- **Befund:** Die App kannte pro Kalendertag genau einen Bautag (`computeDay()`: Tag = Datum). Ein nicht gebauter Tag fiel am nächsten Morgen still heraus; der Foto-Nachholhinweis greift nur für gescannte Tage.
- **Verschieben:** „Nächsten Tag vorbereiten“ zeigt oben die Karte „Noch nicht gebaut“ (bzw. „Noch nicht fertig“, wenn schon gebaut) mit „Auf morgen verschieben“ (PIN wie die Werkstatt). Danach: grüner Regler „Tag 16 auf morgen verschoben“, zurücknehmen nach links mit Rückfrage; die Beutelansicht zeigt den verschobenen Beutel („liegt schon drin“) und den neuen („dazulegen“). Wird der Tag doch noch fertig, löst sich das Verschieben von selbst.
- **Doppeltag:** ein Scan, der Schneemann zeigt einmal die volle Kiste. Heute-Karte „TAG 16 + 17 · HEUTE“ mit Tagespillen, Reihenfolge fest Bauen 16 → Foto 16 → Bauen 17 → Foto 17; danach „TAG 17 · HEUTE · 2 VON 2“. Scan-Karte: „Heute zwei Beutel …“, beide Filmmomente, „Bauanleitung 16“. Der Hinweis „Von Tag N fehlt noch das Foto“ entfällt für verschobene Tage.
- **Kette:** Bleibt wieder ein Tag liegen, werden alle offenen Tage verschoben (16 + 17 + 18 …), immer der älteste zuerst. Nach dem 24. bleibt ein verschobener Tag 24 dran.
- **Technik:** `ak-late` = {Tag: {due, prev}} (logischer Tag, an dem er dran ist), Sync-Schlüssel `late`; `dueDays()`, `workDay()`, `builtDay()`, `postponeOpen()`, `undoPostpone()`, `lateClean()`. Fertig = Fotos da (`plComplete`); „Bauen abgeschlossen“ für einen verschobenen Tag als `x|Tag`.
- Getestet lokal in Chrome (iPhone hoch, iPad quer) mit festgestellter Uhrzeit: Verschieben, Rücknahme per Regler, Vorbereitung, Doppeltag mit Scan-Karte, Bauen und Fotos der Reihe nach, Folgetag normal, Kette über drei und vier Tage; keine Skriptfehler. Nicht prüfbar: echte Kamera, echter Abgleich zweier Geräte. Offline-Cache v35.

## 2026-12-12

### Version 3.8.1 – Scan endet beim Öffnen der Beutelansicht, 3D-Schneemann blendet aus
<sub>Commit [`a49f274`](https://github.com/Lazo7/adventskiste/commit/a49f274c08c1b588e9f127d0dae35190c234c2a4)</sub>

Aus Lazos Beobachtung vom 12.12.: Nach „Bauanleitung“ auf der Scan-Karte liefen hinter Beutel und Teilen Kamerabild und Schneemann weiter; beim Wegschwenken hing der Schneemann in der Luft.

- **Fehler Beutelansicht:** `openBag(d,'card')` blendete nur `#hud` aus, der Scan lief weiter (Kamera, Deckelerkennung, Lichterkette, 3D-Schneemann mit Stimme), auch unsichtbar hinter der Anleitung. **Lösung:** neue Funktion `scanEnd()` (der Teil von `goMenu()` ohne Startseite) beendet den Scan beim Öffnen; der Schnee läuft weiter. „Zurück“ in der Beutelansicht führt zur Startseite (Heute-Karte zeigt „Weiter bauen“), „Bauen abgeschlossen“ wie bisher.
- **Fehler Scan-Ansicht (seit 3.8):** Die 2D-Animation blendete 1,2 s nach Verlust des Aufklebers aus, die eigene Ebene des 3D-Schneemanns (`#ar3d`, `#ar3dHud`) nicht. **Lösung:** `ar3dVis()` blendet sie mit dem Deckel weich aus und wieder ein; Animation und Stimme laufen weiter. `arStop()` setzt die Sichtbarkeit zurück.
- Getestet lokal in Chrome (iPhone hoch) mit simuliertem Scan. Offline-Cache v34.

## 2026-12-09

### Version 3.8 – 3D-Schneemann aus Steinen
<sub>Commit [`b31c777`](https://github.com/Lazo7/adventskiste/commit/b31c777b5ccf3cd9c1ee693273afb3a51120165c)</sub>

Modell, Animation und Testseite von Gemini nach dem Auftrag vom 06.–09.12. (Projektdokument „Auftrag an Gemini: 3D-Schneemann aus Klemmbausteinen“), Stimme in Google AI Studio erzeugt, Einbau und Test durch Claude.

- **Aufbau:** Nach dem Scan entsteht auf dem Deckel eine Schneefläche mit Hügeln, Spuren und Tannenbäumchen, darauf baut sich der Schneemann Stein für Stein auf (348 Teile, 18,6 cm, Maße wie echte Steine). Erster Scan des Tages ca. 17 s, weitere Scans 3 s, Antippen überspringt.
- **Animation:** Kopf drehen und nicken, Arme, Klappmaul beim Sprechen; Oberkörper wippt mit leichter Biegung. Erster Scan: Hut fliegt mit Salto. Leere Kiste: traurig, schläft ein. Nicht gepackt: winkt. Heiligabend: Hut lüften und gewählter Satz.
- **Stimme:** zehn Sätze als `assets/ton/*.m4a` (Stimme Jett, AI Studio), Liste und Sprechblasentext in `assets/ton/ton.json`, austauschbar ohne Code. Melodie wird beim Sprechen leiser (nicht auf iOS, dort ist die Lautstärke fest).
- **Wichtelwerkstatt → Schneemann → Heiligabend-Satz:** vier Sätze, Standard 1, Hörprobe nach der Auswahl, Abgleich über `settings.json` (`eve`).
- **Technik:** `lib/snowman3d.js` (Gemini, mit Korrektur: three.js-Objekte wurden vor dem Laden der Bibliothek angelegt, das Modul startete nicht), Bauplan und Drehpunkte in `lib/schneemann_modell.js`, three.js r170 lokal. Pose aus der Deckel-Homographie, Licht folgt Helligkeit und Farbstich der Kamera. Ohne WebGL 2 oder bei einem Fehler die 2D-Animation.
- **Ohne Kamera:** Der Deckel liegt jetzt schräg von vorn (ca. 35°, echte Perspektive), damit der 3D-Schneemann darauf steht.
- Getestet lokal in Chrome (iPhone hoch, ohne Kamera): Aufbau, Stimmungen, Antippen, „Nochmal“, Werkstatt-Zeile, Rückfall ohne WebGL; keine Skriptfehler. Nicht prüfbar: Kamerabild auf dem echten Deckel. Offline-Cache v33.

## 2026-12-08

### Version 3.7.1 – Beutelansicht nach „Bauen abgeschlossen“
<sub>Commit [`17819ef`](https://github.com/Lazo7/adventskiste/commit/17819ef92ced02081f341593db8e26056201f885)</sub>

Aus Lazos Screenshot vom 08.12. (iPad).

- **Fehler:** Über die Scan-Karte geöffnet („Bauanleitung“ → „Zur Anleitung“), blieb die Beutelansicht nach „Bauen abgeschlossen“ über dem Menü stehen – `goMenu()` blendete sie nicht aus.
- **Lösung:** Die Beutelansicht wird schon beim Öffnen der Anleitung ausgeblendet. Nur „X“ in der Anleitung (ohne „Bauen abgeschlossen“) bringt sie zurück. `goMenu()` blendet sie zusätzlich aus.
- Getestet lokal in Chrome (iPad quer), beide Wege (Scan-Karte und „Weiter bauen“). Offline-Cache v32.

### Version 3.7 – Führendes Foto-Gerät
<sub>Commit [`026e8db`](https://github.com/Lazo7/adventskiste/commit/026e8dba92d495c1a2a5a584f1ecc4ea0ab7f412)</sub>

Aus Lazos Frage vom 07.12., was das iPad meldet, wenn es iPhone-Fotos per Import aufnimmt: In 3.6 trug ein Gerät auch importierte Fotos als eigene ein, iPhone und iPad schrieben dann bei jedem Öffnen ihren Eintrag neu. Plan per Sprache und im Chat am 08.12. abgestimmt, Mockup „Adventskiste – Führendes Foto-Gerät 3.7 (Entwurf)“.

- **Fotoliste neu (`ak-plist` / `plist` in `settings.json`):** je Tag und Ansicht der Hersteller (welches Gerät das Foto gemacht hat) mit Aufnahmezeit und den Geräten, auf denen es liegt. Jedes Gerät setzt nur seine eigenen Häkchen. Gleiche Aufnahmezeit (± 3 s) gilt als dasselbe Foto. Die 3.6-Liste (`photos`) wird einmal übernommen und nicht mehr geschrieben.
- **Führendes Gerät (`lead`):** Das erste Gerät, das selbst fotografiert, wird führend (vorher wird abgeglichen). Wechsel in der Wichtelwerkstatt mit „Dieses Gerät führend machen“.
- **Gerätename (`devs`):** Abfrage beim ersten eigenen Foto (vorbelegt mit iPhone/iPad), änderbar in „Geräte und Fotos“. Eine Web-App bekommt den Namen aus iOS nicht.
- **Foto-Regler:** Auf nicht führenden Geräten ist „Foto vom Tag“ ein Schieberegler mit Schloss und dem Hinweis „Fotos macht meist …“. Nach rechts: Schloss öffnet sich, wird zur Kamera; Farbe Rot (mit weißem Ring) → Grau → Grün, gespiegelt zum Vorbereiten-Regler. Loslassen vor dem Anschlag springt zurück. Auf dem führenden Gerät bleibt der rote Knopf.
- **Galerie:** Kamera-Symbol unten links bei Fotos eines anderen Geräts; antippen zeigt drei Sekunden „Dieses Foto hat … gemacht.“
- **Geräte und Fotos (Wichtelwerkstatt → Fotos):** Name, führendes Gerät, Liste je Foto (gemacht auf · liegt auf). Chip „fehlt hier“ bzw. Umschalter zwischen dem Foto des anderen Geräts und „lokal“. Hinweis, wenn das Foto des führenden Geräts fehlt. Zusammenführen: Sicherung importieren oder teilen (AirDrop).
- **Zweitfotos (IndexedDB `ak-fotos` Version 4, Speicher `lokal`):** Haben zwei Geräte für denselben Tag je ein Foto, wird das des führenden Geräts gezeigt, das andere bleibt als Zweitfoto erhalten.
- **Sicherung:** enthält `Adventskiste_Geraete.json` (Gerät, Hersteller und Aufnahmezeit je Foto) und den Ordner `Zweitfotos/`. Import vom anderen Gerät mit Rückfrage („Sicherung importieren“); gleiche Fotos werden erkannt und übernehmen den Hersteller. Ältere Sicherungen: Hersteller über die Aufnahmezeit in der Liste. Der Import liest jetzt auch die Zeit aus der ZIP.
- Design-Guidelines um Farben und ihre Bedeutung sowie „Hinweise sparsam“ ergänzt (Projektdatei).
- Getestet lokal in Chrome mit zwei simulierten Geräten (iPhone hoch): Regler, Namensdialog, Galerie-Symbol, Geräte und Fotos, Umschalten, Import mit Rückfrage, Sicherung, Übernahme der 3.6-Liste. Offline-Cache v31.

## 2026-12-07

### Version 3.6 – Bauen abgeschlossen, Fotoliste, Scan-Karte
<sub>Commit [`d61f1fe`](https://github.com/Lazo7/adventskiste/commit/d61f1feddf9dd25075b074cb89694f8085e08464)</sub>

Aus Lazos Beobachtungen vom 06./07.12. (zwei Bildschirmvideos, zwei iPad-Fotos) und Request `mxc58rgc1hcb`. Mockup „Adventskiste – Scan-Karte 3.6 (Entwurf)“, Variante B.

- **Bauen abgeschlossen:** Knopf unter der letzten Seite der Anleitung (nur wenn sie über „Weiter bauen“ oder die Scan-Karte geöffnet wurde). Neuer Zustand der Heute-Karte: Scannen → Bauen → Foto → Geschafft; nach dem Bauen wird „Foto vom Tag“ der rote Knopf, „Weiter bauen“ bleibt als zweiter Knopf. Abgleich über `settings.json` (`built`), „Scan zurücksetzen“ setzt es mit zurück.
- **Fotoliste je Gerät:** `ak-photos` / `photos` in `settings.json`, je Tag und Ansicht Gerät, Gerätename und Zeitpunkt. Zusammenführen statt Überschreiben, für eigene Einträge gilt das eigene Gerät. Heute-Karte, Hinweis nach dem Scannen und „Bautag statt Uhrzeit“ berücksichtigen Fotos anderer Geräte („Foto auf dem iPhone gemacht“).
- **Scan-Karte kompakt (Variante B):** Tag und Beutel in einer Zeile, Satz zum Tag klein, „Bauanleitung“ und „Nochmal“ in einer Reihe, das doppelte „Zurück“ entfällt (oben links bleibt „✕ Zurück“). Der Foto-Hinweis ist eine Leiste oben: auf dem iPhone unter „Zurück“, auf dem iPad daneben.
- **Fehler Überlagerung:** „Bauanleitung“ auf der Scan-Karte öffnete die Beutelansicht über der weiterlaufenden Scan-Ansicht (Seiten sind durchsichtig). Die Scan-Ansicht wird jetzt so lange ausgeblendet; wer zur Startseite geht, beendet den Scan sauber.
- **Kamera startet nicht (Scan):** statt stiller Ersatzanimation eine Karte mit Grund (nicht erlaubt mit Weg zur Freigabe, belegt, keine Kamera, antwortet nicht nach 15 s) und „Nochmal versuchen“, „Ohne Kamera weiter“ (bisherige Kiste zum Antippen), „Zum Menü“.
- **Fehler Foto ohne Kamera:** Nach abgelehnter Kamera beim „Foto vom Tag“ blieb nur der Schnee. Jetzt zurück zur Startseite bzw. Galerie mit Hinweis.
- **Anleitung:** Bildschirm bleibt an, solange sie offen ist (Screen Wake Lock, iOS 18.4+ auch als Home-Bildschirm-App). Der Seitenzähler zeigt am Ende die letzte Seite (vorher z. B. 14/16).
- **Beutelansicht:** Bei einem oder zwei bedruckten Steinen stehen sie mittig in gewohnter Größe.
- Offline-Cache v30.

## 2026-12-06

### Version 3.5 – Fotofunktion
<sub>Commit [`6d36b3c`](https://github.com/Lazo7/adventskiste/commit/6d36b3cfd82ac151f73455c376dab00730343352)</sub>

Zweite Lieferung der Korrektur- und Bugfix-Runde: Request `mxb2eg5afbk2` (Feature-Korrektur, kein Bugfix) nach dem Review vom 06.12. Anlass: Tag 4 wurde nach Mitternacht fotografiert und als Tag 5 gespeichert. Dazu Nachbesserungen an der Galerie aus 3.4.

- **Bautag statt Uhrzeit:** Ist der neue Tag noch nicht gescannt und fehlt beim zuletzt gescannten Tag das Foto, gehören „Foto vom Tag“ und der Galerie-Knopf zu diesem Tag (Knopf dann „Tag N fotografieren“). Gilt nur bei „Tag wählen: Heute“.
- **Hinweis nach dem Scannen:** Fehlen Fotos vom Vortag, zeigt die Scan-Karte „Von Tag N fehlt noch das Foto. Nachholen vor dem Weiterbauen?“ mit „Jetzt nachholen“ (fotografiert für Tag N, danach zurück zur Startseite mit dem heutigen Tag) und „Ohne Foto weiter“ (für diese Sitzung ausgeblendet).
- **Rückfrage vor dem Ersetzen:** bei „Neu fotografieren“, „Heute neu fotografieren“ und beim Nachholen, wenn schon Fotos da sind. Die alten Fotos werden Vorversion.
- **Vorversionen:** eigener Speicher `vorversionen` in der Foto-Datenbank (Version 3), je Tag und Ansicht die zuletzt ersetzte Version (beim Finale alle Rundherum-Fotos). Galerie und Diashow sehen sie nicht.
- **Fotos verwalten** (Wichtelwerkstatt → Fotos): Tage mit Fotos, „Verschieben“ zu einem anderen Tag (Dateiname und EXIF-Beschreibung werden angepasst, ein belegter Zieltag wird Vorversion); Vorversionen mit Datum, „Zurückholen“ tauscht mit den jetzigen Fotos.
- **Import und Sicherung:** Ersetzt ein Import vorhandene Fotos (andere Datei), werden die alten Vorversion. Die ZIP-Sicherung enthält die Vorversionen im Ordner `Vorversionen/`, der Import stellt sie wieder her.
- **Galerie:** eine gemeinsame Breite für Kopf, Sequenz, Tagesfoto, AR-Karte und Knopf, berechnet aus Bildschirmbreite und -höhe. Großansicht mit ‹ › und Wischen zwischen den Fotos. Großansicht und Sequenz-Vollbild schließen mit dem X oben rechts (statt „Schließen“ bzw. „Zurück zur Galerie“ unten).
- Offline-Cache v29.

### Version 3.4 – Design und Fehler
<sub>Commit [`ca06be9`](https://github.com/Lazo7/adventskiste/commit/ca06be92e883204ea645c7800c651423cd69ae29)</sub>

Erste von zwei Lieferungen der Korrektur- und Bugfix-Runde (3.5 bringt die Fotofunktion). Gesammelt aus Lazos Screenshots „Bild 1–10“, Entwurf und Freigabe über das Mockup „Design und Fehler 3.4“.

- **Fehler Heute-Karte:** Waren Scannen, Bauen und Fotos erledigt, blieb „Foto“ als aktueller Schritt stehen. Jetzt sind alle drei abgehakt.
- **Fehler nach dem Neustart:** Die Startseite fragte die Fotos ab, bevor der Fotospeicher geladen war; die Abfrage scheiterte still und „Bauen“ wirkte wieder offen. Die erste Darstellung wartet jetzt, bis das ganze Skript geladen ist.
- **Startseite:** Heute-Karte mit 50 px Radius und fester Höhe für die Knöpfe (beim Scannen mit dem Hinweis „Zuerst die Kiste scannen.“), weiches Überblenden zwischen den Zuständen. „Galerie“ und „Einstellungen“ als Kapseln, so breit wie die Heute-Karte und 48 px hoch; „Galerie“ blendet nach dem Foto aus, ohne dass die Seite springt.
- **Galerie (vorher Fotoalbum):** Umschalter Vorne/Hinten neben dem Titel, Sequenz als breites Bild mit weißem, weich gerundetem Play-Dreieck, größeres Tagesfoto mit Tag als Schild. Sequenz-Vollbild und Großansicht zoomen weich aus dem angetippten Bild auf und beim Schließen zurück (ohne Animation bei „Bewegung reduzieren“).
- **Nächsten Tag vorbereiten:** keine Plus/Minus mehr. „Vorbereitung abgeschlossen“ zweizeilig im Schieberegler; nach links schieben: Grün → Grau (bis 42 % des Wegs), Grau bis 50 %, dann → Rot (bis 90 %), „rückgängig“ blendet ein; am Anschlag Rückfrage, danach PIN wie bisher.
- **Beutelzuordnung:** Tütenzahl nur noch hier und nur bei offener Wichtelwerkstatt: „×n“ (leicht gold unterlegt) antippen → Rückfrage „Anzahl anpassen?“ → Minus/Plus und „Fertig“. Der Hinweis „n Tüte(n) … bereitlegen“ steht jetzt in der Beutelbox.
- **Querformat:** Überschriften in einer Zeile, Beutelbox und Box der Steine auf einer Linie und gleich hoch; Beutelbox schmal, die Steine nutzen den Rest und die Höhe. Auf dem iPad feste Maße, mittig.
- **Rundungen:** Knöpfe bleiben Kapseln; Kartenradius = Knopfradius + Innenabstand (Heute-Karte 50, Scan- und Rückfrage-Karten 42, Einführung 46, Vollbild-Leiste 38, Beutelbox 36). Neu in den Design-Guidelines.
- Offline-Cache v28.

## 2026-12-05

### Version 3.3 – Das ganze Haus in AR
<sub>Commit [`d8f601a`](https://github.com/Lazo7/adventskiste/commit/d8f601a0cd7006cc16596d3dd267efdd58eab024)</sub>

Neue Funktion (Phase B des Ablaufplans 3D-Modelle). Entwurf und Freigabe über das Mockup „Gesamtmodell 3.3“, Variante B.

- **Gesamtmodell:** `assets/3d/haus.usdz` (etwa 18 MB) für Apple AR Quick Look, in Originalgröße (rund 60 × 51 × 27 cm mit Transporter und Baumhaus). Grundlage ist die Studio-Datei zu Set 21330 von Rebrickable, Teilegeometrie aus der LDraw-Bibliothek. Verdeckte Röhren unter den Steinen sind weggelassen und Rundungen vereinfacht (rund 450.000 Dreiecke).
- **Figuren:** Kevin, Harry, Marv, Kate und der alte Marley mit Schneeschaufel, einfach nachgebaut (Haar- und Kleidungsfarben, Standardgesicht). Kevin steht vor der Tür, Harry und Marv am Transporter, Kate und Marley vorne am Garten.
- **Fotoalbum:** Karte „Das ganze Haus – In AR auf den Tisch stellen“ über „Heute fotografieren“ (`assets/3d/haus.webp` als Vorschau); antippen öffnet Apple AR. Die Fotofelder werden dafür etwas kleiner.
- **Wichtelwerkstatt → Fotos:** Schalter „Ganzes Haus in AR“ (wird mit den Einstellungen über GitHub abgeglichen). Nach Tag 24 schaltet er sich einmalig von selbst ein, sobald alle Fotos gemacht sind.
- Nur auf Geräten mit Apple AR Quick Look (iPhone, iPad); sonst bleibt die Karte verborgen. Android und Windows sind als Request vorgemerkt.
- Noch ohne Sticker am Modell: die folgen, sobald die Beutelabschnitte aus Studio da sind.
- Quellenhinweis unter „Versionen“ um Rebrickable ergänzt. Offline-Cache v27.

### Version 3.2 – Beutelansicht mit 3D-Teilen
<sub>Commit [`5d42512`](https://github.com/Lazo7/adventskiste/commit/5d425127fea7ae093c141b04509c0277fe32a8a0)</sub>

Neue Funktion, setzt den Request „Beutelzuordnung wird überarbeitet“ um. Entwurf und Freigabe über das Mockup „Beutelansicht 3.2“.

- **Beutelansicht:** Beutelsymbol aus der Anleitung, als Vektorgrafik nachgezeichnet, mit der Beutelnummer; bei mehreren Tüten „×2“ bzw. „×3“ daneben. Darunter auf hellem Grund wie in der Anleitung:
  - Sticker: der Bogen in 3D, die Sticker des Tages rot umrandet, die übrigen blass (`assets/3d/boegen/bogen<1|2>_tag<TT>.webp`, 18 Bilder).
  - Bedruckte Steine: jedes Teil in 3D in Anleitungsperspektive mit „1x“/„2x“ (`assets/3d/teile/stk<Nr>.webp`, 37 Motive). Sticker 8 und 10 sitzen auf derselben Tür: sie ist eine Animation, die sich alle 2 Sekunden dreht (`stk08_10.webp`).
- **Vor der Anleitung:** „Weiter bauen“ auf der Heute-Karte und „Bauanleitung“ auf der Tageskarte nach dem Scan öffnen zuerst die Beutelansicht, dann geht es mit „Zur Anleitung“ weiter – an allen Tagen, auch ohne Sticker. Der Knopf bleibt unten sichtbar.
- **Beutelzuordnung:** Liste im Stil der Einstellungen; heute gold umrandet mit „HEUTE“, erledigte Tage ausgegraut und abgehakt; Antippen öffnet die Beutelansicht. Die gelbe Markierung für mehrere Tüten und „Anzahl bearbeiten“ entfallen.
- **Tüten je Beutel:** Minus/Plus direkt in der Beutelansicht, nur bei offener Wichtelwerkstatt.
- **Nächsten Tag vorbereiten:** zeigt dieselbe Ansicht für den nächsten Tag, darunter wie bisher „Vorbereitung abgeschlossen“.
- **Querformat:** Beutel links, Teile rechts.
- Sticker 32 heißt „Makkaroni-Packung“ (vorher „Geldbündel“).
- Die alten Bilder `assets/sticker/` (Anleitungsausschnitte und Sticker) entfallen. Die 3D-Bilder lädt die App beim ersten Ansehen und hält sie dann offline vor. Offline-Cache auf v26.
- Herkunft der 3D-Bilder: Teilegeometrie aus der LDraw™-Teilebibliothek (ldraw.org, CC BY 4.0), gerendert mit three.js; Sticker von den eigenen Bögen gescannt. Hinweis dazu unter „Versionen“ → Quellen.

### Version 3.1.1 – Tag 6: Bilder zum Nummernschild
<sub>Commit [`33f4779`](https://github.com/Lazo7/adventskiste/commit/33f47799e337248eca5e15e58cbb0c94cf7c8d8b)</sub>

Korrigierte Daten. Seit 2.5.1 steht das Nummernschild „AEK37“ (Sticker 3) an Tag 6 als zwei Einträge in der Liste – vorne und hinten am Transporter – mit den Bildern `s3a.webp` und `s3b.webp`. Diese Bilder waren nie im Repo; in „Nächsten Tag vorbereiten“ erschien statt des Anleitungsausschnitts ein kaputtes Bild.

- `s3a.webp`: Ausschnitt Anleitung Tag 6, Seite 8, Schritt 17 (vorne, Front mit Scheinwerfern).
- `s3b.webp`: Ausschnitt Seite 13, Schritt 27 (hinten, Leiste mit Rücklichtern).
- Das alte `s3.webp` entfällt. Alle Sticker-Einträge der 24 Tage geprüft: Es fehlt kein Bild mehr.
- Offline-Cache auf v25.

### Version 3.1 – Einstellungen auf allen Geräten gleich
<sub>Commit [`d18267a`](https://github.com/Lazo7/adventskiste/commit/d18267acfdaff330bd311b32c1f077599e1388b8)</sub>

Neue Funktion für die Wichtelwerkstatt, der Tagesablauf der Kinder bleibt gleich: Nebenversion. Umgesetzt nach den Requests „Settings Sync“ und „Kamera bleibt nach Nutzung aktiv“ und der Abstimmung vom 05.12.

- **Einstellungen-Sync** über `settings.json` im Repo, mit demselben GitHub-Schlüssel wie die Requests. Abgeglichen werden Tageswechsel, bedruckte Steine statt Sticker, Beutelanzahl, QR-Aufkleber-Format, „Vorbereitung bestätigt“, Einmessung des Deckels, „heute schon gescannt“ und die PIN. Je Einstellung zählt die neueste Änderung.
- **Geräte ohne Schlüssel** lesen nur: Eigene Änderungen gelten auf dem Gerät und werden als „Nur hier“ angezeigt, neuere Werte von GitHub gewinnen.
- **Abgleich** beim Start, beim Zurückkehren in die App, beim Öffnen der Einstellungen, nach jeder Änderung und mit „Jetzt abgleichen“. Beim Tippen auf „Kiste scannen“ schaut die App parallel zum Kamerastart nach, ob heute schon auf einem anderen Gerät gescannt wurde.
- **Wichtelwerkstatt:** Die Zeile „Requests-Sync (GitHub)“ heißt jetzt **„Sync mit GitHub“**; die Seite zeigt den Stand von Einstellungen und Requests.
- **Kamera:** geht 15 Sekunden nach dem Verlassen des Scans aus (vorher 2 Minuten). Ein schnelles „Nochmal“ startet weiterhin sofort.
- Bleiben auf dem Gerät: Einführung gesehen, GitHub-Schlüssel, offene Werkstatt, gewählter Tag, eigene Musik, Fotos.
- Hinweis: Das Repo ist öffentlich, also auch `settings.json` – einschließlich des Prüfwerts der PIN. Abgestimmt: Die PIN schützt nur vor Neugier und Versehen, nicht vor Absicht.
- Offline-Cache auf v24.

### Version 3.0 – Heute-Karte, Wichtelwerkstatt, einheitliche Navigation
<sub>Commit [`d3c7704`](https://github.com/Lazo7/adventskiste/commit/d3c77045c0cf823197d0c819a129fe3c504256dc)</sub>

Hauptversion, weil sich der tägliche Ablauf der Kinder auf der Startseite ändert. Umgesetzt nach dem Request „Menü bereinigen“ und dem abgestimmten Mockup.

- **Startseite mit Heute-Karte:** Tag, Beutel und die Schritte **Scannen · Bauen · Foto**. Der große rote Knopf zeigt den nächsten Schritt: „Kiste scannen“, nach dem Scan „Weiter bauen“ (öffnet die Anleitung des Tages) mit „Foto vom Tag“ darunter, nach den Fotos „Geschafft!“ mit dem Beutel von morgen und „Fotoalbum ansehen“. Bauen gilt mit den Fotos als fertig; ohne Foto bleibt der Schritt offen und lässt sich im Album nachholen.
- **Kein Spoiler mehr:** Vor dem Scan gibt es auf der Startseite keine Anleitung. „Baufortschritt“ heißt jetzt **Fotoalbum**. Der Knopf „Sticker (n)“ auf der Tageskarte entfällt; die Sticker-Ansicht beim Bauen kommt mit dem Request zur Beutelzuordnung.
- **Einstellungen neu sortiert** als gruppierte Liste. Frei: Musik im Fotoalbum (eigene Auswahlseite), Einführung. Darunter die **Wichtelwerkstatt** (vorher Eltern-Bereich) mit Schloss: Heute und morgen (Tag wählen, **Nächsten Tag vorbereiten**, neuer Tag und volle Kiste), Kiste einrichten, Bauen, Fotos, Werkstatt (PIN ändern, Requests-Sync), Zurücksetzen. „Werkstatt öffnen“ mit PIN, offen bis „Werkstatt abschließen“, App zu oder 10 Minuten ohne Tippen.
- **Navigation:** „Zurück“ oben links auf jeder Unterseite statt „Fertig“ unten; Wischen vom linken Rand nach rechts wirkt genauso (in der installierten App). Unten stehen nur noch echte Aufgaben wie „Vorbereitung abgeschlossen“ oder „Heute fotografieren“.
- **Rückfragen als Karte im App-Stil** statt Browser-Fenster: Scan zurücksetzen, Einmessung löschen, Request löschen, Änderungen verwerfen.
- **Versionen und Requests im neuen Stil:** Versionsverlauf als Liste zum Aufklappen, Requests nach Status gruppiert mit „Neuer Request“ als Hauptknopf; nach dem Speichern zurück in die Liste.
- **iPad:** Listen stehen mittig mit höchstens 560 px Breite.
- Offline-Cache auf v23.

## 2026-12-04

### Version 2.6.1 – Kiste scannen: Wege zurück
<sub>Commit [`785c622`](https://github.com/Lazo7/adventskiste/commit/785c622694a459bc1f8c242a819672c7d699fde7)</sub>

Bugfix aus dem Request vom 04.12.: Wurde beim Scannen nichts erkannt oder brach die Kamera ab, kam man nicht mehr ins Menü, und der Schnee lief weiter. Umgesetzt nach dem abgestimmten Mockup.

- **„Zurück“** oben links ist beim Scannen von Anfang an da, auch ohne Kamera („Tippe auf die Kiste“). Der Hinweis rückt darunter und darf zweizeilig sein.
- **Nach 10 s** ohne Erkennung wechselt der Hinweis auf „Näher ran – der Aufkleber muss ganz ins Bild“.
- **Nach 20 s** erscheint die Karte **„Wo ist die Kiste?“** mit „Weiter suchen“ (Zeit startet neu) und „Beenden“ (Menü). Die Kamera sucht weiter; wird die Kiste noch erkannt, geht es normal weiter. Der Schnee wird solange etwas schwächer.
- **Kamera aus:** Ein Wächter prüft jede Sekunde, ob das Kamerabild noch läuft. Endet die Kamera oder steht das Bild 3 s lang, stoppen Kamera und Schnee, und die Karte **„Die Kamera ist aus“** bietet „Neu starten“ und „Zum Menü“.
- Wer während der Kamera-Freigabe schon „Zurück“ tippt, landet sauber im Menü, die Kamera startet nicht mehr nachträglich.
- Offline-Cache auf v22.

### Version 2.6 – Vorbereitung bestätigen, Tageswechsel, Beutelzuordnung
<sub>Commit [`f7a81d4`](https://github.com/Lazo7/adventskiste/commit/f7a81d4fc4c3a77e02f8cf41517f7a0069953ea5)</sub>

- **Vorbereitung bestätigen:** Unter „Nächsten Tag vorbereiten“ gibt es im manuellen Modus den Knopf **„Vorbereitung abgeschlossen“** (mit Eltern-PIN, rückgängig machbar). Die Bestätigung merkt sich die App intern. Erst ab dem nächsten Tageswechsel gilt die Kiste wieder als voll, und dann wechseln auch Tag und Beutel.
- **Neuer Tag und volle Kiste** (Eltern-Bereich):
  - **Automatisch zur Uhrzeit** (Standard 00:00): neuer Tag und volle Kiste immer gleichzeitig zur gewählten Uhrzeit.
  - **Manuell nach Bestätigung:** Der Tag wechselt zur gewählten Uhrzeit. Voll ist die Kiste nur, wenn die Vorbereitung für diesen Tag bestätigt wurde. Sonst zeigt der Schneemann „Die Kiste ist noch nicht gepackt – Gleich geht’s los!“. Beim Umstellen gilt der laufende Tag als gepackt. „Scan von heute zurücksetzen“ markiert den Tag ebenfalls als gepackt.
- **Beutelzuordnung** (vorher „Tüten je Beutel“): je Beutel die Zahl der Tüten und daneben die Sticker mit Bogen bzw. die Zahl der Drucksteine. **„Anzahl bearbeiten“** blendet − und + erst nach der Eltern-PIN ein. „Auf Liste zurücksetzen“ gibt es nur im Bearbeiten-Modus.
- **KEEP OUT (Nr. 10)** gibt es doch als bedruckten Stein, er sitzt auf der Rückseite der Tür. Der Hinweis an Tag 13 entfällt.
- Offline-Cache auf v21.

## 2026-12-03

### Version 2.5.1 – Sticker und Tüten nach echten Daten
<sub>Commit [`4f048f4`](https://github.com/Lazo7/adventskiste/commit/4f048f4fcf6e759ca57d5704b7ba84caec186fd2)</sub>

Umsetzung von Request 6 vom 03.12.2026.
- **Sticker neu abgeglichen:** Alle 24 Anleitungen habe ich über die Sticker-Nummern im Text der PDF erneut ausgewertet und mit den eingescannten Stickerbögen verglichen.
  - Neu: **Tag 3 (Beutel 4) – Sticker 19, Familienbild.** Er fehlte bisher.
  - Die übrigen Tage stimmten: 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 19, 21, 23 und 24.
  - Alle Beschreibungen sind nach den Stickerbögen korrigiert.
- **Zwei Bögen:** Bogen 1 hat die Sticker 1–25. **Bogen 2 ist die Spiegelfolie** mit den Stickern 26–34 und wirkt deshalb im Scan dunkel. Je Tag steht, welcher Bogen gebraucht wird. Zu jedem Sticker gibt es jetzt neben dem Ausschnitt aus der Anleitung auch ein Bild des Stickers selbst (`assets/sticker/k<Nr>.webp`).
- **Bedruckte Steine (Steinedrucker):** mit dem Foto des Sets abgeglichen. Alle Sticker sind als Stein dabei, auch die doppelten (3, 6, 32). Nur **Nr. 10 „KEEP OUT“** fehlt. Die App zeigt an Tag 13 deshalb „7 bedruckte Steine und Bogen 1 – 1 Sticker“.
- **Tüten je Beutel** laut Liste: Beutel 2, 3, 11 und 24 je 2 Tüten, Beutel 18 und 21 je 3, alle anderen 1 – zusammen 32 Tüten. Die bisher gespeicherten Werte werden einmalig durch die Liste ersetzt. Die Seite zeigt jetzt die Summe, markiert mehr als eine Tüte gelb und hat „Auf Liste zurücksetzen“.
- **Requests-Review:** Requests 1, 3, 4 und 5 → Umgesetzt · 2.5, Request 6 → Umgesetzt · 2.5.1, Request 2 (3D) → Geparkt.
- Offline-Cache auf v19.

### Version 2.5 – Eltern-Bereich, Einführung, Requests-Sync
<sub>Commit [`610728e`](https://github.com/Lazo7/adventskiste/commit/610728e8622a17cd8850bd0339f7b1a8cfeb8afd)</sub>

Umsetzung der Requests 1, 3, 4 und 5 vom 03.12.2026.
- **Eltern-Bereich** (Einstellungen → „Eltern-Bereich“, PIN einmal pro Sitzung):
  - Tag wählen
  - **Alle Anleitungen:** alle 24 Tagesanleitungen zum Öffnen, der heutige Tag ist markiert. Die Original-PDF passt mit 255 MB nicht ins Repo, GitHub erlaubt höchstens 100 MB pro Datei.
  - **Scan von heute zurücksetzen:** Der nächste Scan zeigt wieder die volle Kiste.
  - **PIN ändern:** 4–6 Ziffern, gilt auf diesem Gerät (`ak-pin`, als SHA-256).
  - Requests-Sync (GitHub) einrichten
  - Eltern-Bereich sperren
- **Einführung beim ersten Start:** sechs Karten (Willkommen, Kiste scannen, Bauanleitung, Nächsten Tag vorbereiten, Baufortschritt, Eltern-PIN). Auf der letzten Karte wird die Eltern-PIN festgelegt. Mit „Später“ gilt weiter die bisherige PIN. Wieder aufrufbar über Einstellungen → „Einführung ansehen“.
- **Requests-Sync über GitHub:**
  - Die Liste liegt als `requests.json` im Repo. Synchronisiert wird beim Start, beim Speichern oder Löschen, beim Öffnen der Liste, wenn das Gerät wieder online ist, und mit ↻ von Hand.
  - Lesen geht ohne Anmeldung. Schreiben braucht einen GitHub-Schlüssel (fine-grained, nur dieses Repo, „Contents: Read and write“), der nur auf dem Gerät gespeichert wird.
  - Zusammenführen: Jeder Request hat eine Kennung. Text (`t`, `c`, `u`, `d`) und Review-Status (`s`, `v`, `n`, `sm`) werden getrennt nach ihrem Zeitstempel zusammengeführt. Eine Textänderung auf dem Gerät überschreibt also nie den Status. Gelöschte Requests bleiben als Löschmarke erhalten, damit sie nicht von einem anderen Gerät zurückkommen.
  - Gleichzeitiges Schreiben: GitHub lehnt veraltete Stände ab. Die App lädt dann neu, führt zusammen und versucht es erneut, bis zu viermal.
  - **Status je Request:** Neu, Geplant · Version, Umgesetzt · Version, Geparkt, dazu eine Notiz aus dem Review. „Nur hier“ markiert Requests, die noch nicht auf GitHub sind.
- Offline-Cache auf v18.

## 2026-12-02

### Version 2.4 – Requests
<sub>Commit [`6ad567f`](https://github.com/Lazo7/adventskiste/commit/6ad567f1f543f914f42efaf28cf6f328d32fe862)</sub>

- Neu: **Requests**, eine Sammlung von Ideen und Wünschen für die App, aufgebaut wie in der Arbeitszeit-App. Erreichbar über die Versionsseite („Was ist neu?“ → „Requests (n)“).
- **Neuer Request:** großes Textfeld. Ein angefangener Entwurf bleibt erhalten, bis er gespeichert wird, auch nach dem Schließen. „Speichern“ legt den Request an und leert das Feld für die nächste Idee.
- **Abgegebene Requests:** Liste, neueste oben, mit Datum. Antippen öffnet den Request zum Bearbeiten (mit „Angelegt am … · geändert am …“), × löscht nach Rückfrage. Ungespeicherte Änderungen werden vor dem Verlassen abgefragt.
- **Kopieren** oder **Als .txt** teilen (`adventskiste-requests-JJJJ-MM-TT.txt`), nummeriert mit Datum.
- Gespeichert auf dem Gerät (`ak-requests`, Entwurf `ak-reqDraft`). Die **Fotosicherung** enthält die Requests als `Adventskiste_Requests.json`. Beim Import werden sie zusammengeführt: neue kommen dazu, und bei gleichen Requests gewinnt die neuere Fassung.
- Offline-Cache auf v17.

### Version 2.3.3 – Geisterbild im Rahmen
<sub>Commit [`0b3a3bb`](https://github.com/Lazo7/adventskiste/commit/0b3a3bba41ded36658871846573ded6455dc1791)</sub>

- Beim Fotografieren saß das Geisterbild vom Vortag zu weit oben statt genau im quadratischen Rahmen. Ursache: Die Position wurde gesetzt und gleich danach von einer allgemeinen Angabe (`inset`) wieder überschrieben. Jetzt liegt es deckungsgleich im Rahmen.
- Offline-Cache auf v16.

### Version 2.3.2 – Baufortschritt quadratisch und aufrecht
<sub>Commit [`a7ec9c0`](https://github.com/Lazo7/adventskiste/commit/a7ec9c063fc75a89bd48e57dcc91800449bd7390)</sub>

- **Format 1 : 1:** Galerie, Diashow und Video zeigen von jedem Foto die quadratische Mitte. Die kurze Seite bleibt ganz, die lange wird gleichmäßig beschnitten. Das Originalfoto bleibt vollständig gespeichert und kommt auch so in die Sicherung. Das Video ist jetzt 1080 × 1080.
- **Galerie:** Sequenz oben und Tagesbild unten sind gleich groß und quadratisch. Der Umschalter ist nur noch ein Wort: **Vorne**, **Hinten** bzw. an Tag 24 **Rundherum**.
- **Fotografieren:** Ein quadratischer Rahmen zeigt den späteren Ausschnitt, außerhalb ist das Kamerabild abgedunkelt. Das Geisterbild vom Vortag liegt genau im Rahmen.
- **Quer gehaltenes Handy oder iPad:** Beim Auslösen liest die App den Lagesensor und speichert das Foto aufrecht, der Rahmen zeigt dann „Wird aufrecht gespeichert“. Auf iPhone und iPad fragt das System einmal nach „Bewegung und Ausrichtung“. Ist die Displaydrehung an und die App dreht mit, wird nichts doppelt gedreht.
- **Großansicht:** Neuer Knopf **„Drehen“** dreht das Foto in 90°-Schritten im Uhrzeigersinn und speichert es, auch für schon gemachte Fotos.
- Offline-Cache auf v15.

### Version 2.3.1 – Runder Kopf
<sub>Commit [`8ac0295`](https://github.com/Lazo7/adventskiste/commit/8ac02951335c77e8ba81083202ff647811b31bbd)</sub>

- Der Kopf des Schneemanns war oben gerade abgeschnitten, weil der Hut ihn im Original verdeckt. Wenn der Hut hüpft, sah man die Kante. Jetzt ist der Kopf zu einer vollständigen runden Form ergänzt, mit derselben Schnee-Struktur und der blauen Schattierung am linken Rand (`assets/body.webp`).
- Das linke Auge, das an der Kante halb fehlte, ist vervollständigt.
- Der Hut liegt als eigene Ebene vor dem Kopf.
- Offline-Cache auf v14, damit das neue Bild auf allen Geräten ankommt.

### Version 2.3 – Schneemann steht auf
<sub>Commit [`231b27b`](https://github.com/Lazo7/adventskiste/commit/231b27b40f2f0b2af85ac9de9853311e50dd7ae5)</sub>

- **Neue Animation:** Der Schneemann löst sich vom Deckel. Sein Oberkörper rollt sich wie ein Blatt Papier, das man an einer Kante hochzieht, mit leichter Krümmung nach oben und kommt dem Betrachter entgegen. Die untere Kante bleibt am Deckel.
- **Deckel bleibt abgedeckt:** Wo der Schneemann war, liegt eine schlichte Fläche in Deckelfarbe mit Punkten (`assets/bg.webp`). Dazu fallen Schneeflocken, und ein weicher Schatten fällt unter den aufgerollten Teil.
- **Erster Scan des Tages (Kiste voll):** Er richtet sich schwungvoll auf und wippt aufgeregt, grinst breit, und der Hut fliegt mit Salto und Funken hoch. Eine Sprechblase mit Geschenk sagt „Heute ist was drin! Schau in die Kiste!“. Melodie wie bisher.
- **Jeder weitere Scan am selben Tag (Kiste leer):** Er richtet sich nur halb auf, schaut traurig und schüttelt den Kopf. Die Sprechblase mit Mond sagt „Heute ist die Kiste leer … Morgen wieder!“. Danach sinkt er zurück und schläft mit „Z Z Z“ ein. Dazu eine kurze, leise Melodie.
- Neuer Tag ab **Mitternacht**. Wer über die Einstellungen einen anderen Tag wählt, sieht für diesen Tag wieder die volle Animation. „Nochmal“ auf der Tageskarte wiederholt dieselbe Animation.
- Die **Lichterkette** leuchtet bei beiden Animationen.
- Technik: Die Animation läuft auf einem Canvas im Deckel-Koordinatensystem und wird in Streifen perspektivisch gebogen. Die alte SVG-Animation (wackeln, grinsen) ist ersetzt.
- Offline-Cache auf v13.

### Version 2.2.2 – Aufkleber wahlweise hoch oder quer
<sub>Commit [`9ed997d`](https://github.com/Lazo7/adventskiste/commit/9ed997db76b9d1d9c69e75dce39d252c1b32d756)</sub>

- **Umschalter Hochformat / Querformat** in der Druckansicht des QR-Aufklebers; die App merkt sich die Wahl.
- **Hochformat** ist wieder der ursprüngliche Aufkleber (9 × 12, 11,25 × 15, 14 × 18,75 cm, PDF A4 hoch), unverändert in Layout und QR-Inhalt (`#adventskiste`).
- **Querformat** wie in 2.2.1 (16 × 12, 20 × 15, 25 × 18,75 cm, PDF A4 quer, QR-Inhalt `#adventskiste-q`).
- Erkennung: Die App liest am QR-Code ab, welcher Aufkleber klebt. Mit dem alten Hochformat-Aufkleber bleibt die bisherige Einmessung gültig, es muss nicht neu eingemessen werden. Nur beim Wechsel auf den anderen Aufkleber ist einmal „Deckel einmessen“ nötig.

### Version 2.2.1 – Aufkleber im Querformat
<sub>Commit [`b20419c`](https://github.com/Lazo7/adventskiste/commit/b20419c7392039dcf4b1ef290c0c38bc985f6f73)</sub>

- **QR-Aufkleber im Querformat 4 : 3:** gleiche Höhe wie bisher, dafür breiter. Der QR-Code sitzt links und ist rund 1,5-mal so groß, der Text („UNSERE Adventskiste für Karla, Andrea & Lazo – Hier scannen“) steht rechts daneben.
- Größen **16 × 12 cm, 20 × 15 cm, 25 × 18,75 cm** (Höhen wie bisher 12 / 15 / 18,75 cm); die PDF ist jetzt A4 quer mit Schnittmarken.
- Der neue Aufkleber hat eine eigene Kennung im QR-Code (`#adventskiste-q`). Die App erkennt, welcher Aufkleber auf der Kiste klebt, und deckt jeweils die richtige Fläche ab.
- Die Einmessung merkt sich, mit welchem Aufkleber sie gemacht wurde. Klebt ein anderer Aufkleber auf der Kiste, leuchtet bis zum neuen Einmessen nur der Rahmen um den QR-Code, und die App weist darauf hin.
- Offline-Cache auf v11.

## 2026-12-01

### Version 2.2 – Galerie im Baufortschritt
<sub>Commit [`cbcfc74`](https://github.com/Lazo7/adventskiste/commit/cbcfc748b04c7af74cde2b4c284a0cceea3abbc2)</sub>

- „Baufortschritt“ öffnet jetzt eine **Galerie** statt direkt Kamera oder Diashow.
- **Oben:** Vorschaubild der Sequenz mit Play-Knopf; Tipp spielt sie im Vollbild (mit „Als Video speichern“).
- **Mitte:** antippbares Wort **„von vorne / von hinten“** (an Tag 24 zusätzlich „rundherum“). Es schaltet die Sequenz und das Tagesbild um. Die Sequenzen von vorne und von hinten enden mit dem Finale rundherum.
- **Unten:** einzelne Tage mit Pfeilen oder Wischen durchblättern (nur Tage mit Fotos), bei „rundherum“ die 12 Finale-Fotos. Ein Tipp zeigt das Foto groß mit „Neu fotografieren“.
- **„Heute fotografieren“** in der Galerie, hervorgehoben solange die Fotos des Tages fehlen, sonst „Heute neu fotografieren“. Nach dem Fotografieren landet man in der Galerie beim neuen Tag.
- Videodatei heißt jetzt nach der Ansicht, z. B. `Adventskiste_Baufortschritt_vorne.mp4`.
- Offline-Cache auf v10.

### Version 2.1 – Nächsten Tag vorbereiten, bedruckte Steine, Musik
<sub>Commit [`de561a6`](https://github.com/Lazo7/adventskiste/commit/de561a679e005c66fabeb75d74d38f9320487455)</sub>

- Neuer Menüpunkt **Nächsten Tag vorbereiten** auf der Startseite: zeigt Tag und Beutelnummer des nächsten Tages, wie viele Tüten mit dieser Nummer bereitgelegt werden müssen und ob der Stickerbogen gebraucht wird – mit Bild jedes Stickers aus der Anleitung.
- **Tüten je Beutel** (Einstellungen): für jeden der 24 Beutel in Bau-Reihenfolge die Anzahl der Tüten, mit − und +. Vorbelegt: Beutel 2 und 3 je 2 Tüten, sonst 1.
- **Bedruckte Steine statt Sticker** (Einstellungen): Wer die Sticker durch bedruckte Steine ersetzt, sieht statt „Sticker“ die passenden bedruckten Steine („ersetzt Sticker 25 – Michael-Jordan-Aufsteller“).
- Tageskarte nach dem Scannen: Knopf „Sticker (n)“ bzw. „Steine (n)“ an Tagen, an denen Sticker angebracht werden.
- Sticker-Zuordnung aus den 24 Anleitungen ermittelt (Tage 5, 6, 7, 8, 9, 10, 11, 13, 14, 16, 19, 21, 23, 24); Bilder unter `assets/sticker/`.
- **Musik im Baufortschritt:** Diashow und Video spielen jetzt das Glocken-Motiv aus „Schtschedryk“ (Carol of the Bells, Leontowytsch 1916, gemeinfrei). In den Einstellungen lässt sich stattdessen eine eigene Musikdatei wählen; sie bleibt nur auf dem Gerät und wird auch ins Video übernommen. „Standardmusik“ stellt zurück. Beim Scannen bleibt Jingle Bells.
- Offline-Cache auf v9.

### Version 2.0 – Baufortschritt
<sub>Commit [`551c742`](https://github.com/Lazo7/adventskiste/commit/551c742eaee767224fe0544d45165da4f44ea0d3)</sub>

- Neuer Menüpunkt **Baufortschritt** auf der Startseite: Nach dem Bauen macht man zwei Fotos (schräg von vorne, schräg von hinten); jedes Foto kann übernommen oder wiederholt werden.
- **Geisterbild:** Das Foto vom Vortag liegt halbdurchsichtig über dem Kamerabild, damit jeden Tag aus derselben Perspektive fotografiert wird (abschaltbar).
- **Finale an Tag 24:** zusätzlich 12 Fotos rundherum, selbst ausgelöst, „Letztes wiederholen“ möglich.
- Sind die Fotos des Tages vorhanden, spielt ein erneuter Tipp auf „Baufortschritt“ die Diashow: erst alle Tage von vorne, dann von hinten, dann das Finale (zweimal rundherum), mit Überblendung, Tagesbeschriftung und Melodie.
- **Als Video speichern:** Die Diashow wird im Browser als Video aufgenommen (MP4 bzw. WebM, mit Musik) und über das Teilen-Menü weitergegeben.
- **Fotos sichern / importieren** (Einstellungen): Sicherung als ZIP mit sprechenden Dateinamen (`Adventskiste_Tag01_Beutel02_1-vorne.jpg`, `…_2-hinten.jpg`, `Adventskiste_Tag24_Beutel24_3-rund-01.jpg`); zusätzlich steht in jedem Foto eine EXIF-Beschreibung (`Adventskiste;Tag=01;Beutel=02;Ansicht=vorne;Nr=00`) samt Aufnahmedatum. Import nimmt ZIP-Dateien oder einzelne Fotos und ordnet sie über EXIF oder Dateinamen wieder richtig ein – zum Übertragen auf ein anderes Gerät oder nach dem Löschen des Speichers.
- Fotos liegen im Browser-Speicher (IndexedDB `ak-fotos`) des Geräts; die App bittet um dauerhaften Speicher.
- „Einstellungen“ sitzt jetzt ganz unten über dem Versionshinweis.

### Version 1.5 – Startseite und Versionshinweis
<sub>Commit [`c098d2b`](https://github.com/Lazo7/adventskiste/commit/c098d2b53cb26d69fbd689c588a4a02bff932774)</sub>

- Startseite: „UNSERE LEGO“ über dem Titel.
- Versionshinweis ganz unten auf der Startseite; Tipp darauf öffnet „Was ist neu?“ mit allen Versionen.

### Version 1.4.1 – Aufkleber unter der Animation abgedeckt
<sub>Commit [`7cc7bec`](https://github.com/Lazo7/adventskiste/commit/7cc7bec5c3c3c6e1b01133efe8b079344c7f72ee)</sub>

- Die Fläche des Aufklebers (inkl. ca. 1,5 cm Papierrand) wird mit dem passenden Ausschnitt des Original-Deckelfotos übermalt – unter der Animation ist vom Aufkleber nichts mehr zu sehen.
- Die Abdeckung wird aus dem QR-Code berechnet und passt damit zu jeder Druckgröße des Aufklebers.
- In der Vorschau beim Einmessen wird die QR-Umrandung nicht mehr eingeblendet.

### Version 1.4 – Einstellungen, Einmessen, Erkennung, Tageskarte, Aufkleber-PDF
<sub>Commit [`af9b378`](https://github.com/Lazo7/adventskiste/commit/af9b3782daaadeddd85b0c674af1c8a674618873)</sub>

- „Anderen Tag ansehen“ → **Einstellungen** (ohne PIN).
- Einstellungen: Tag wählen (neue PIN), Deckel einmessen mit Statusanzeige, Einmessung zurücksetzen, QR-Aufkleber.
- **Deckel einmessen neu:** Standbild, Ecken antippen und danach verschieben; Eckkreise mit ausgeschnittenem Viertel, das sich an den Deckelkanten ausrichtet; Lupe beim Ziehen; alle vier mit „Fertig“ bestätigen; Vorschau mit „Speichern“ / „Ecken korrigieren“. Das Hinweisfeld lässt Antippen durch und blendet sich beim Ziehen aus.
- **Erkennung QR + Wangen:** QR-Suche in voller Auflösung bzw. im Ausschnitt um die letzte Fundstelle, `BarcodeDetector` auf Android; die Wangen dienen als zusätzliche Messpunkte (gewichtete, normalisierte Ausgleichsrechnung); kurze QR-Aussetzer werden über die Wangen überbrückt; adaptive Glättung. Im Test mit nachgestellten Kamerabildern sank die Abweichung an den Deckelecken von bis zu 18 auf 0–4 Bildpunkte.
- Einmessung speichert jetzt auch die Wangenpositionen (`ak-lid-v2`); alte Einmessungen (`ak-lid-v1`) funktionieren weiter.
- Tageskarte klappt nach 5 s zu einer schmalen Leiste zusammen; Tipp klappt sie auf.
- QR-Aufkleber als A4-PDF mit Schnittmarken in drei Größen; Hinweistext außerhalb des Aufklebers; Ausgabe über das Teilen-Menü (Drucken funktionierte in der Home-Bildschirm-App nicht).
- Kamera läuft nach dem Schließen einer Anleitung zuverlässig weiter.

### Version 1.3 – Schneemann-Deckel
<sub>Commit [`5b67701`](https://github.com/Lazo7/adventskiste/commit/5b67701f60c237d7fb2fc82e6d3b437be35d0e47)</sub>

- Leuchtrahmen und Lichterkette folgen der Kontur des Deckels statt eines Rechtecks um den QR-Code.
- Schneemann aus dem Deckelfoto freigestellt und animiert (Wackeln, Hut, Grinsen, Wangen, Blinzeln).
- Erste Version von „Deckel einmessen“ (vier Ecken antippen).
- Ohne Kamera wird der Schneemann-Deckel statt einer gezeichneten Geschenkkiste gezeigt.

## 2026-11-30

### Version 1.2 – Bauanleitung im eigenen Betrachter
<sub>Commit [`692eec0`](https://github.com/Lazo7/adventskiste/commit/692eec02016fe5a13af731c830a3abb45e5f720f)</sub>

- PDFs öffnen in der App (PDF.js) mit Seitenzahl, Zoom und Schließen-Kreuz, das beim Antippen erscheint; Android-Zurück-Taste schließt.
- iOS: Kamerabild bleibt nach „Zurück“ und erneutem Scannen im Vollbild.

### Version 1.1.1 – iOS-Korrekturen
<sub>Commit [`0279a1f`](https://github.com/Lazo7/adventskiste/commit/0279a1f043854e27ad8a7b7893c65e11f72ebf2a)</sub>

- Melodie wird vorab gerendert und über ein Audio-Element abgespielt (iOS hat Web Audio stummgeschaltet).
- Kamerafreigabe wird wiederverwendet, damit iOS nicht bei jedem Scan neu fragt.

### Version 1.1 – PWA, PIN
<sub>Commit [`e652e48`](https://github.com/Lazo7/adventskiste/commit/e652e4874c6f856fc1a9a67dc3c35611b3454165)</sub>

- App-Icon (Kalenderblatt mit Geschenkbox, Stern und Beutel), Manifest, Offline-Cache.
- PIN-Sperre für den Tagessprung.

### Version 1.0 – Erste Version
<sub>Commit [`08d8845`](https://github.com/Lazo7/adventskiste/commit/08d88452b49fd738f1885c943b55b545981db91f)</sub>

- Scan-App mit Melodie, Lichteffekten und Tageskarte; Rätsel-Tipps an Tag 1–4, Filmabend an Tag 5.
- 24 Bauanleitungen als einzelne PDFs mit Titelseite und Tagesnummer.
- QR-Aufkleber zum Drucken.
