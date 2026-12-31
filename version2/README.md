# Version 2 (in Planung)

Ziel: weniger loses Löten, beide LDRs analog messen, kein Streulicht von den Anzeige-LEDs.

- Controller bleibt ein D1 mini, auf Buchsenleisten gesteckt.
- Lochplatine 4 × 6 cm, quer eingebaut: links die LDRs (hinten) und etwa 13 mm darüber die Anzeige-LEDs (vorne), rechts der D1 mini mit USB nach rechts. Oben und unten wird der Rand abgesägt, erst nach dem Bestückungsplan.
- LDRs: zweimal GL5528 oder die vorhandenen. Beide hängen an A0 und werden abwechselnd über D5 und D6 eingeschaltet. Der Spannungsteiler des D1 mini (ca. 320 kΩ) dient als Gegenwiderstand.

## Test auf dem Steckbrett

![Steckplan](steckplan.svg)

Firmware: [therme-test.yaml](therme-test.yaml), zeigt „Licht Rot“ und „Licht Grün“ in Volt. Hell ergibt eine hohe, dunkel eine niedrige Spannung.

Stand: Firmware kompiliert (ESPHome 2026.12.3), noch nicht an der Hardware getestet.

## Bestückungsplan für die Lochplatine

**Erst sägen und löten, wenn der Test auf dem Steckbrett und an der Therme geklappt hat.**

![Bestückung von vorne](bestueckung-vorne.svg)

![Rückseite](bestueckung-hinten.svg)

Teile: D1 mini mit Stiftleisten, 2 Buchsenleisten 8-polig, 2 × 330 Ω, LED 5 mm rot und grün, 2 LDRs, isolierte Litze.

Reihenfolge:

1. Durch die Lochreihen 2 und 13 sägen (Platine wird etwa 28 mm hoch), Kanten entgraten.
2. Drähte 1 bis 7 und die beiden Widerstände einsetzen. Enden bei den LDRs (B8, G8, B11, G12, H11) vorne löten, alle anderen hinten.
3. Buchsenleisten in L3 bis S3 und L12 bis S12 löten. Dabei den D1 mini aufstecken, damit sie gerade stehen.
4. Lötbrücken nach den Bildern setzen.
5. Mit dem Multimeter ohne D1 mini prüfen, siehe unten.
6. LDRs und Anzeige-LEDs erst einlöten, wenn das Gehäuse gezeichnet ist. Davon hängt ihre Höhe ab.

| Messung ohne D1 mini, ohne LDRs und LEDs | Sollwert |
|---|---|
| B9 – O12 (D5), G9 – P12 (D6) | Durchgang |
| B10 – M12 (A0), G10 – M12 (A0) | Durchgang |
| B4 – R3 (G), G4 – R3 (G) | Durchgang |
| B5 – O3 (D2), G5 – N3 (D1) | 330 Ω |
| R3 (G) – S3 (5V), R3 (G) – S12 (3V3) | kein Durchgang |
| M12 – O12, O12 – P12, M12 – P12, N3 – O3 | kein Durchgang |

`bestueckung.py` zeichnet beide Bilder und prüft dabei die Verbindungen.
