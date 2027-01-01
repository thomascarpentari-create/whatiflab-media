# HUMANS. WHY? – Produktionsordner

Kanal: https://www.youtube.com/@HumansWhyAI (Kanal-ID UCbTM9luniU6p1Zub9pdo5JQ)

- `folgen/` – eine JSON-Datei pro Folge (Text, Bilder, Überschriften, Quellen)
- `bilder/` – alle KI-Bilder aus Flow, nach Folge sortiert; `flow/b01.jpg` (Moderator) und `flow/b05.jpg` (Roboter im Orbit) sind die festen Start- und Schlussbilder
- `pipeline/` – `tts.py` (Stimme), `render.py` (Video), `build.sh` (beides)

## Aufbau einer Folge
1. Hook (Ereignis + trockener Satz)
2. 3 bis 5 Themen oder Fragen, je ein Punkt plus ein sarkastischer Nachschlag
3. Schluss: "Why? Because you're human. I'm just the AI. I don't have to live here. You do. Follow ..."

## Zeichen im Sprechtext (`say`)
- `|` kurze Pause, `||` mittlere Pause, `/` Pause vor der Pointe
- `^` am Satzanfang: überrascht (höher, schneller)
- `~` am Satzanfang: enttäuscht (tiefer, langsamer) – für Pointen
- Abkürzungen: "AI" und "GTA six" zusammen schreiben. "A I" wird falsch als "uh eye" gesprochen (geprüft 31.12.2026)

## Bilder pro Thema
`imgs`: Liste der Bilder, `_cuts`: Anteil der Szene (0 bis 1), ab dem das jeweilige Bild kommt. Drei Bilder pro Thema: Aufbau, Pointe, Nachschlag.

## Regeln
- Nur belegte Fakten, Quelle in `src`. Keine erfundenen Zitate. Keine Witze über Krieg und Tote.
- Bilder ohne Text, Logos, echte Personen. Hinweis "AI-generated images and voice" bleibt im Bild.
- Nichts wird ohne Freigabe von Thomas veröffentlicht.

## Genaue Untertitel (seit 31.12.2026)
`pipeline/tts_timed.py` statt `tts.py`: legt Untertitel (`cap_at`) und Bildwechsel (`img_at`) auf die echte Sprechzeit, damit Pointen nicht zu früh erscheinen. `img_dy` in der JSON schiebt ein Bild nach unten, wenn die Überschrift ein Gesicht verdeckt. Vorlage: `folgen/jahr-2026-top5.json`.

## Lange Folgen im Querformat
Ordner `pipeline/lang/`, Vorlage `folgen/jahr-2026-lang.json`. Ablauf:
1. `tts_lang.py` (liegt neben `tts.py` im Suchpfad) erzeugt Stimme und Zeitleiste `tl.json`.
2. `prep.py` ordnet Fotos (`p:`) und animierte Grafiken (`g:`) zu und holt die Symbole.
3. `rend.py` rendert `index.html`/`main.js` mit Chrome in zwei Teilen, danach mit ffmpeg zusammensetzen.
Die Pfade in den Skripten zeigen auf den damaligen Arbeitsordner und müssen angepasst werden. Symbole: Google Noto Emoji (npm `@iconify-json/noto`, Apache 2.0). `thumb.py` baut das Vorschaubild.

Flow: Das kostenlose Limit lag am 31.12.2026 bei rund 20 Bildern am Tag.
