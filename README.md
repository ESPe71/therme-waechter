# Thermenwächter

Überwacht die rote und die grüne LED einer Viessmann Vitodens 200-W rein optisch und meldet Störungen an Home Assistant. Kein Eingriff in die Therme.

![Ansichten](bilder/ansichten.png)

## Stand

- Gehäuse Version 7 in ABS gedruckt: LDRs und LEDs passen. Die Raste griff nicht, der Deckel saß etwas locker.
- Version 8 behebt beides, noch nicht gedruckt. Neu sind nur Grundplatte und Deckel, Hauptteil und LDR-Abdeckung sind unverändert.
- Firmware: `esphome config` ist gültig und die Störungslogik ist simuliert. Noch nicht kompiliert und nicht auf Hardware getestet.
- Offen: Vorwiderstände der LDRs ausmessen, Automation für die Push-Nachrichten in Home Assistant.

## Aufbau

![Verdrahtungsschema: D1 mini mit zwei LDRs und zwei Anzeige-LEDs](bilder/verdrahtung.svg)

| D1 mini | Anschluss |
|---|---|
| D1 (GPIO5) | LDR vor der grünen LED |
| D2 (GPIO4) | LDR vor der roten LED |
| D5 (GPIO14) | grüne Anzeige-LED über 470 Ω nach G |
| D6 (GPIO12) | rote Anzeige-LED über 470 Ω nach G |

Je LDR: `3V3 – R – Pin – LDR – G`. Beleuchtet liegt der Pin auf Low.
Startwert für R sind 100 kΩ. Besser ist R = √(R_hell × R_dunkel), gemessen im gedruckten Gehäuse.
Hell muss der LDR unter R/3 liegen, dunkel über 3 × R.

Von vorne gesehen ist links Rot (Störung) und rechts Grün (Betrieb).

## Auswertung

- Rot zählt erst ab 100 ms Leuchtdauer.
- Blinkpausen bis 5 s werden überbrückt.
- „Störung“ wird nach 30 s gemeldet.

## Firmware

1. `firmware/secrets.example.yaml` als `secrets.yaml` kopieren und ausfüllen. Die Datei wird nicht eingecheckt.
2. `esphome run firmware/therme-waechter.yaml`

## Gehäuse

![Schnitt](bilder/schnitt.png)

Druckdateien liegen in `gehaeuse/druck`, die 3MF enthält alle vier Teile.

| Druckeinstellung | Wert |
|---|---|
| Material | ABS (gedruckt) oder PETG, schwarz (wichtig für die Lichtdichtheit) |
| Wandlinien | 4 |
| Deck- und Bodenschichten | je 5 bis 6 bei 0,2 mm Schichthöhe |
| Füllung | 25 bis 30 %, z. B. Gyroid |
| Stützen | keine |

Die Quelle in `gehaeuse/quelle` ist im Partdown-Format der 3D-Builds-Artefakte von Claude.

Maße: 39 × 37,4 × 18,8 mm, dazu LED-Kuppeln (2,5 mm) und Klebeband.

Lüftung: Einlass unten, Auslass vorne unter den LEDs. Die Schlitze liegen vor der Platine, damit kein Raumlicht direkt auf die LDRs fällt.

### Zusammenbau

![LDRs einkleben, Drähte nach oben führen, Abdeckung mit den Kerben nach oben einlegen](bilder/ldr-einbau.svg)

1. LDRs in die Taschen legen, Schlangenlinie zur Therme. Am Rand mit wenig Heißkleber oder Sekundenkleber-Gel fixieren. Sekundenkleber vor dem Schließen auslüften lassen.
2. Drähte durch die Kerben der LDR-Abdeckung führen und die Abdeckung einlegen, Kerben nach oben zu den Anzeige-LEDs. Erst nach dem Messen der LDRs festkleben.
3. Drähte direkt an den D1 mini löten, ohne Stiftleisten. Darunter sind 3,3 mm Platz.
4. D1 mini einlegen: Metallmodul nach vorne, USB nach rechts.
5. 5-mm-LEDs von innen in den Deckel schieben, testen und außen am Kragen festkleben. Von vorne gesehen sitzt Rot links und Grün rechts. Lange Beine über 470 Ω an D5 (Grün) und D6 (Rot), kurze Beine gemeinsam an G. Alles isolieren, dann den Deckel aufdrücken.

   ![Anzeige-LEDs einschieben, im Deckel verbinden und Drähte unter der Platine zu D5, D6 und G führen](bilder/led-einbau.svg)

6. Grundplatte mit doppelseitigem Klebeband aufkleben. Die beiden Lichtöffnungen und die Rastzunge unten rechts frei lassen.
7. Hauptteil von rechts einschieben, bis es einrastet.
