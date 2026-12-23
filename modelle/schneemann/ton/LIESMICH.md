# Tonspuren des 3D-Schneemanns (`modelle/schneemann/ton/`)

Seit Version 3.8. Die App liest `ton.json`. Jeder Satz ist eine eigene Datei, und der Text in `ton.json` erscheint in der Sprechblase.

## Austauschen
- Eine Datei mit gleichem Namen ersetzen (z. B. eine eigene Aufnahme als `voll_1.m4a`), oder in `ton.json` Text und Dateiname ändern. Code muss dafür nicht angefasst werden.
- Neue Datei zusätzlich in `sw.js` in die Liste `SHELL` eintragen und den Cache-Namen um eins erhöhen, damit sie offline verfügbar ist.
- Fehlt eine Datei, zeigt der Schneemann nur die Sprechblase. Das Klicken beim Aufbau erzeugt die App selbst (`klick` ist leer).
- Mehrere Einträge je Stimmung: Die App wählt zufällig, nie zweimal denselben hintereinander. `tag24` wählt den Satz, der in der Wichtelwerkstatt unter „Heiligabend-Satz“ eingestellt ist (Standard 1).

## So wurden die Sätze erzeugt (09.12.2026)
- Google AI Studio → Generate speech (kostenlose Stufe), Stimme **Jett** („Warm and empathetic · Deep pitch“).
- Stil (Feld „Style“), immer mit diesem Anfang: `German, spoken by a kind elderly grandfather in his late sixties with a soft, slightly raspy, warm voice.` Danach je Stimmung:
  - voll: `Cheerful and gently excited, smiling, unhurried and very clear for young children.`
  - leer: `Gentle, softly sympathetic and cozy-sleepy, a little sad, calm slow pace, a comforting sigh at the pause, getting quieter and drowsy toward the end.`
  - ungepackt: `Friendly, lightly conspiratorial and reassuring, a warm playful wink in the voice, calm and clear pacing for young children.`
  - tag24 Satz 1 und 2: `Playfully theatrical and mischievous, mock-dramatic with a warm friendly chuckle underneath, clearly spoken and funny for children, never scary or harsh.`
  - tag24 Satz 3 und 4: `Festive, warm and joyfully celebratory Christmas Eve delivery, a glowing friendly smile in the voice, clear and unhurried pacing for young children.`
- Im Textfeld steht nur der gesprochene Satz.

## Umwandeln (WAV aus AI Studio → m4a)
```bash
ffmpeg -y -i eingabe.wav \
  -af "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_silence=0.1:start_threshold=-40dB,areverse,loudnorm=I=-16:TP=-1.5:LRA=7" \
  -ac 1 -ar 48000 -c:a aac -b:a 56k -movflags +faststart ausgabe.m4a
```
AAC in .m4a, mono, 48 kHz, 56 kbit/s, ca. −16 LUFS. Alle Dateien zusammen ca. 350 KB.
