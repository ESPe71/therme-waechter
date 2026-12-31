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

Einkaufsliste:

| Teil | Anzahl |
|---|---|
| D1 mini (ESP8266, Micro-USB) mit 2 Stiftleisten, 8-polig | 1 |
| Lochplatine 4 × 6 cm, Raster 2,54 mm, doppelseitig | 1 |
| Buchsenleiste 8-polig, 8,5 mm hoch | 2 |
| Widerstand 330 Ω, 1/4 W | 2 |
| Fotowiderstand GL5528 | 2 |
| LED 5 mm rot / grün | je 1 |
| Isolierte Litze, ca. 0,14 mm² | 0,5 m |
| USB-Netzteil 5 V, mindestens 0,5 A | 1 |
| Micro-USB-Datenkabel, Griffstück höchstens 12 × 10 mm | 1 |
| Doppelseitiges Klebeband, Lötzinn, Filament | etwas |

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

## Gehäuse (Entwurf, noch nicht gedruckt)

![Ansichten des Gehäuses](gehaeuse/ansichten.png)
![Schnitt durch LDR-Schächte und D1 mini](gehaeuse/schnitt.png)

Außenmaß 65,8 × 32,8 × 29,6 mm, dazu 2,5 mm LED-Kuppeln und Klebeband. Vier Teile: Grundplatte, Hauptteil, LDR-Halter, Deckel. Alle ohne Stützen druckbar. 3D-Modell: <https://claude.ai/artifact/5dbh6paWkaKrDDFeFQd3HH>

Die Dateien in `gehaeuse/entwurf/` beruhen auf Annahmen. Vor dem Druck messen:

| Maß | Annahme |
|---|---|
| Platz ab der Mitte zwischen den Therme-LEDs: links / rechts / oben / unten | 17,2 / 48,6 / 21,5 / 11,3 mm |
| Freier Schiebeweg nach rechts | etwa 45 mm |
| Vorsprünge rechts der Grundplatte | höchstens 1,5 mm |
| Platine nach dem Sägen | 60 × 28 × 1,6 mm |
| Mitte Lochspalte A bis linker Platinenrand | 5,9 mm |
| Höhe der Buchsenleiste | 8,5 mm |
| D1 mini: Oberkante Buchse bis Oberkante Metallmodul | 6,8 mm |
| D1 mini: Überstand links über die Pinreihe | 8,2 mm, höchstens 8,5 mm |
| LDR | 5,1 × 4,3 × 2 mm |
| Griffstück des USB-Steckers | höchstens 12 × 10 mm |

Die Raste der Grundplatte sitzt oben, damit das Gewicht auf der festen unteren Schiene liegt. Beim Aufkleben die Federzunge oben rechts frei lassen. Die Zunge ist etwas straffer als bei Version 1 (Parameter `tongue`: kürzer = straffer).

Montage: LDR-Beine durch LDR-Halter und Platine stecken und vorne löten. Den Deckel als Lötlehre für die Anzeige-LEDs nehmen. D1 mini aufstecken, Platine ins Hauptteil setzen, Deckel aufdrücken.

Lötstellen hinten in den Reihen 8 und 11 höchstens 1,5 mm hoch lassen, sonst sitzt der LDR-Halter nicht.
