# Themes der Adventskiste (seit App 3.15)

Ein Theme ändert nur das Aussehen. Seit 3.15 kennt die App **Farb-Rollen**: Jede Stelle im Stil sagt, *welche Aufgabe* eine Farbe hat (z. B. Hauptaktion, Karte, Schrift), nicht *welche* Farbe es ist. Ein Theme legt nur die Farben dieser Rollen fest, je Modus hell und dunkel, und bringt bei Bedarf Schrift, Hintergrund, Wink und eigene Regeln mit.

**Ein neues Theme braucht keinen App-Code:** einen Ordner unter `themes/` und einen Eintrag in `themes/themes.json`. Die App lädt die Liste beim Start aus dem Netz und merkt sie sich für den nächsten Start.

## 1 Eintrag in `themes/themes.json`

```json
{"key": "noir", "id": "noir", "name": "Noir", "v": "1.0",
 "css": "themes/noir/theme.css", "modes": ["dunkel", "hell"],
 "auto": ["12-21"], "schnee": "punkte",
 "kopf": "<div class=\"thWink\">präsentiert in <b>NOIR</b></div>",
 "labels": {"anleitung": "Bauanleitung", "zurAnleitung": "Zur Anleitung"},
 "scripts": [], "global": ""}
```

| Feld | Bedeutung |
|---|---|
| `key` | Kurzname, wird in der Einstellung gespeichert und mit GitHub abgeglichen (`theme`). Nie ändern. |
| `id` | Wert von `data-theme` am `<html>`; alle Regeln des Themes beginnen mit `html[data-theme="<id>"]`. |
| `name` | So heißt das Theme in der Auswahl. |
| `v` | Theme-Version. Erhöhen, wenn sich Dateien des Themes ändern (die App lädt sie dann neu). |
| `css` | Stildatei des Themes. Ohne `css` gilt das Theme als Standard (nur der erste Eintrag). |
| `modes` | Welche Modi das Theme kann. Der erste ist der Grundmodus, falls ein Modus fehlt. |
| `auto` | Tage (`MM-TT`), an denen „Automatisch“ dieses Theme wählt. |
| `schnee` | `punkte` (Schneeflocken), `kritzel` (gezeichnete Flocken wie Battleplan) oder ab App 3.17 `motive`. Farbe von Punkten und Kritzeln: Rolle `--c-snow`. |
| `motive` | Nur mit `"schnee": "motive"`: `bilder` (`hell` und `dunkel`, je eine Liste von SVG-Dateien im Ordner, mit `width`/`height`), `zahl` (Anzahl auf dem iPhone, iPad bis zum 2,2-Fachen), `groesse` (`[von, bis]` Höhe in px, oder eine Liste davon je Bild), `bewegung` (`fallen`, `steigen`, `flackern`), `drehen` (`false` = aufrecht). |
| `szene` | Ab App 3.17: HTML, das hinter der Startseite in `#szene` steht; Aussehen und Lage im `theme.css`. Siehe Abschnitt 3. |
| `kopf` | HTML, das auf der Startseite direkt unter „Adventskiste“ eingefügt wird (Wink, Deko). |
| `labels` | Andere Beschriftungen: `anleitung` (Scan-Karte), `zurAnleitung` (Beutelansicht). |
| `scripts`, `global` | Optionale Skripte, der Reihe nach geladen. `global` ist ein Objekt mit `start()`, `stop()` und optional `refresh()` (Modus gewechselt), z. B. `BP` für die gezeichneten Formen von Battleplan. |

## 2 Die Farb-Rollen (`--c-…`)

Standard · dunkel steht in `index.html` (`:root`), Standard · hell direkt darunter. Ein Theme setzt alle Rollen für hell und für dunkel:

```css
html[data-theme="noir"]{ /* Grundwerte, z. B. hell */ }
html[data-theme="noir"][data-mode="dunkel"]{ /* dunkel */ }
```

| Rolle | Aufgabe | Standard dunkel |
|---|---|---|
| `--c-scheme` | `light` oder `dark` (Formularelemente, Rollbalken) | `dark` |
| `--c-page` | Hintergrund der Seite (Farbe oder Verlauf) | Nachtblau-Verlauf |
| `--c-ink` | Schrift | `#FFFFFF` |
| `--c-surf` | volle helle Flächen (Chips, Tageskarte innen) | `#FFFFFF` |
| `--c-veil`, `--c-veil-k` | durchscheinende Flächen (Karten, Nebenwege); `-k` verstärkt (>1) oder schwächt (<1) sie | `#FFFFFF`, `1` |
| `--c-line` | Linien, Rahmen, Ringe | `#FFFFFF` |
| `--c-on` | Schrift auf Gold und auf hellen Flächen | `#0B1C36` |
| `--c-bg`, `--c-bg-amin` | Grund von Blättern und Leisten; `-amin` = Mindest-Deckkraft | `#0B1C36`, `0%` |
| `--c-bgline` | Linien in Grundfarbe | `#0B1C36` |
| `--c-bg2`, `--c-bg2line` | zweiter Grund (Verlaufsende, Karten) | `#1C3F6B` |
| `--c-sheet`, `--c-sheet2` | Melde-Blatt (Request-Modus) | `#13284A`, `#1D2A3D` |
| `--c-head` | Überschriften, Akzent-Schrift | `#F6C343` |
| `--c-gold`, `--c-goldline` | Nebenaktion („ja, gern“) als Fläche bzw. Linie | `#F6C343` |
| `--c-shade`, `--c-shade-max` | Schatten; `-max` = höchste Deckkraft | `#05070C`, `100%` |
| `--c-surf2`, `--c-surf3` | helle Kacheln (Beutel, Steine) | `#E6E8EC`, `#E9EEF5` |
| `--c-mute` | gedämpfte Schrift auf hellen Flächen | `#3B4A63` |
| `--c-warn`, `--c-warn2` | Achtung als Schrift (Listen) | `#FF9A9A`, `#FFB3BC` |
| `--c-snow` | Farbe des Schnees | `#FFFFFF` |
| `--c-bar` | Farbe der Statusleiste (iPhone/iPad) | `#0B1C36` |

Fest bleiben (Bedeutung in der ganzen App gleich): Hauptaktion `--red` (`#D7263D`), Grün für erledigt, Grau als Übergang im Regler, Kamera, Fotos und 3D-Schneemann.

## 3 Eigene Regeln

Nach den Rollen folgen eigene Regeln, immer mit `html[data-theme="<id>"]` davor, z. B. Schrift (`@font-face` mit Dateien im Ordner, Lizenz dazulegen), Hintergrundbild, Karten, Wink (`.thWink`). Regeln, die Regeln der App überstimmen müssen, mit `:is(#bpx#bpx,*)` verstärken (siehe Battleplan).

Grundsätze: Design-Richtlinien der App gelten (Rollen, Knopfstaffel, 80-%-Regel, Kontrast). Keine Bilder, Figuren oder Zitate aus Filmen; Motive selbst zeichnen. „Bewegung reduzieren“ beachten.

**Szene (ab App 3.17):** `#szene` füllt den Bildschirm hinter der Startseite. Die Bodenlinie ist `bottom: var(--sz-boden)`; sie liegt knapp unter der Oberkante von „Einstellungen“, auf dem iPhone quer am unteren Rand. Vorbild sind die sechs Themes 2.0: eine Kachel `.g` (150 px hoch, waagerecht wiederholt), Objekte `.t0`, `.t1` darauf, ein Maß `--s` je Format (iPhone 1, iPad 2, iPhone quer 1,25) und darunter eine Bodenfläche als `::after`. Auf dem iPhone ist zwischen „Galerie“ und „Einstellungen“ nur ein Streifen von rund 65 px zu sehen: Wichtiges dort hinein. Schrift in SVG-Dateien vorher in Pfade umwandeln.

## 4 Liefern und offline (seit App 3.16)

Eine Theme-Lieferung ändert weder `index.html` noch `sw.js` und bekommt keine App-Version. Sie besteht aus dem Ordner und dem Eintrag in `themes.json`:

- `base`: Ordner des Themes, z. B. `"themes/noir/"`.
- `files`: **alle** Dateien im Ordner, die das Theme braucht (CSS, Skripte, Schriften, Bilder), relativ zu `base`. Die App holt sie und hält sie offline bereit.
- `v`: eigene Nummer. **Bei jeder Änderung an einer Datei erhöhen**, sonst behalten die Geräte die alte Fassung. Neue Themes beginnen mit 1.0.

Fehlt eine Datei beim Holen, bleibt auf dem Gerät die bisherige Fassung (ein neues Theme erscheint dann noch nicht). Gemeinsame Bibliotheken liegen in `lib/`; eine neue Bibliothek gehört in den Theme-Ordner.

## 5 Vorhandene Themes

| Theme | Ordner | Version | Modi |
|---|---|---|---|
| Standard | (in `index.html`) | 1.0 | dunkel, hell |
| Battleplan | `themes/battleplan/` | 2.0.1 (3.15: Farb-Rollen, dunkel „Taschenlampe“; 2.0.1: dunkle Schrift auf Gelb) | hell, dunkel |
| Little Nero’s Pizza | `themes/nero/` | 2.0 (Wink „In 24 Tagen gebaut oder Papa zahlt die Pizza!“, Lieferauto, „Speisekarte“) | dunkel, hell |
| Paris | `themes/paris/` | 2.0 (Wink „Bonjour aus Paris“, Luftpost, „Reiseführer“) | dunkel, hell |
| Polka | `themes/polka/` | 2.0 (Wink „und eins, zwei, POLKA!“, Akkordeon, „Notenbuch“) | dunkel, hell |
| Noir | `themes/noir/` | 2.0 (Wink „präsentiert in NOIR“, Filmstreifen, „Drehbuch“) | dunkel, hell |
| Maccaroni | `themes/maccaroni/` | 2.0 (Wink „mit KÄSEMAKKARONI“, Mikrowelle, „Rezept“) | dunkel, hell |
| Badezimmer | `themes/badezimmer/` | 2.0 (Wink „mit AFTERSHAVE“, Spiegel, „Rasieranleitung“) | dunkel, hell |
