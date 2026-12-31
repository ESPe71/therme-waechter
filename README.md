# Thermenwächter

Überwacht die rote und die grüne LED einer Viessmann Vitodens 200-W rein optisch und meldet Störungen an Home Assistant. Kein Eingriff in die Therme.

![Ansichten](bilder/ansichten.png)

## Stand

- Gehäuse Version 7 in ABS gedruckt: LDRs und LEDs passen. Die Raste griff nicht, der Deckel saß etwas locker.
- Version 8 ist gedruckt und passt besser. Neu sind nur Grundplatte und Deckel, Hauptteil und LDR-Abdeckung sind unverändert.
- Firmware kompiliert und auf dem D1 mini in Betrieb, Gerät in Home Assistant eingebunden. LDR-Erkennung und Anzeige-LEDs noch nicht an der Hardware getestet.
- LDRs ausgemessen, Vorwiderstände festgelegt: R1 = 330 kΩ, R2 = 1 MΩ.
- Offen: Automation für die Push-Nachrichten in Home Assistant.

## Aufbau

![Verdrahtungsschema: D1 mini mit zwei LDRs und zwei Anzeige-LEDs](bilder/verdrahtung.svg)

| D1 mini | Anschluss |
|---|---|
| D1 (GPIO5) | LDR vor der grünen LED |
| D2 (GPIO4) | LDR vor der roten LED |
| D5 (GPIO14) | grüne Anzeige-LED über 330 Ω nach G |
| D6 (GPIO12) | rote Anzeige-LED über 330 Ω nach G |

Je LDR: `3V3 – R – Pin – LDR – G`. Beleuchtet liegt der Pin auf Low.

| | LDR hell | LDR dunkel | Vorwiderstand |
|---|---|---|---|
| Grün (D1) | 63 kΩ | 1,5 bis 1,6 MΩ | R1 = 330 kΩ |
| Rot (D2) | 570 Ω mit eigener LED | 14,9 MΩ | R2 = 1 MΩ |

Bei anderen LDRs neu messen: Hell muss der LDR unter R/3 liegen, dunkel über 3 × R. Guter Mittelwert ist R = √(R_hell × R_dunkel).
R2 ist bewusst größer gewählt, weil die rote LED der Therme schwächer sein dürfte als die Test-LED. Mit 1 MΩ wird Rot bis etwa 320 kΩ erkannt.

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

„Links“ und „rechts“ gelten immer von vorne gesehen, mit der USB-Öffnung rechts.

![LDRs einkleben, Drähte nach oben führen, Abdeckung mit den Kerben nach oben einlegen](bilder/ldr-einbau.svg)

1. **LDRs einsetzen**
   - Links sitzt der LDR für Rot, rechts neben der USB-Öffnung der für Grün. Die Schlangenlinie zeigt nach hinten zur Therme und liegt mittig in der Lichtöffnung.
   - Mit wenig Heißkleber oder Sekundenkleber-Gel am Rand fixieren, nichts auf die Vorderseite bringen.
   - Sekundenkleber einige Stunden offen auslüften lassen und keinen Aktivator verwenden, sonst kann ein weißer Belag den LDR trüben.
2. **LDR-Drähte und Abdeckung**
   - Drähte bis an den LDR isolieren und nach Rot und Grün beschriften.
   - Beide Drähte eines LDR flach nach oben durch dieselbe Kerbe führen und nicht einklemmen. Die Kerben zeigen zu den Anzeige-LEDs.
   - Grün geht an D1, Rot an D2, der jeweils zweite Draht an G. Die Polung ist egal.
   - Abdeckung erst nur mit Klebeband fixieren und nach dem Messen festkleben.
3. **LDRs messen,** bevor sie an den D1 mini kommen, siehe unten. Die Werte für R1 und R2 stehen oben unter „Aufbau“, bei anderen LDRs neu bestimmen.
4. **Anzeige-LEDs einsetzen**

   ![Anzeige-LEDs einschieben, im Deckel verbinden und Drähte unter der Platine zu D5, D6 und G führen](bilder/led-einbau.svg)

   - Zuerst testen: 3V3 über 330 Ω an das lange Bein, G an das kurze.
   - Von innen in den Deckel schieben, bis der Kragen am Block anliegt. Rot sitzt links, Grün rechts. Von innen gesehen ist das vertauscht.
   - Die kurzen Beine und die abgeflachten Seiten zeigen zueinander. Außen am Kragen festkleben.
   - Kurze Beine verbinden und gemeinsam an G führen. Lange Beine über je 330 Ω an D5 (Grün) und D6 (Rot).
   - Die Widerstände liegen quer in der LED-Kammer. Alle blanken Stellen isolieren.
   - Die Drähte gehen durch die Öffnung in der Zwischenwand und unter der Platine entlang. Etwa 5 cm Reserve lassen, damit sich der Deckel abnehmen lässt.
5. **D1 mini anschließen und einlegen**

   ![Gesamtschema: D1 mini von hinten mit R1 bis R4, beiden LDRs, beiden Anzeige-LEDs und allen Verbindungen zu G](bilder/gesamtschema.svg)

   - USB vorher abziehen. Das Bild zeigt die Rückseite, auf der gelötet wird.
   - An G kommen vier Anschlüsse zusammen. Die beiden schwarzen LDR-Drähte und die beiden kurzen LED-Beine jeweils vorher verbinden, dann gehen nur zwei Drähte an G. Direkt daneben liegt 5V, dort kommt nichts hin.
   - Vor dem Einstecken von USB prüfen, dass zwischen 3V3 und G kein Durchgang ist.
   - Drähte direkt anlöten, ohne Stiftleisten. Unter der Platine sind 3,3 mm Platz, auch für R1 und R2. Von hinten gesehen liegen die Pins spiegelverkehrt.
   - Metallmodul nach vorne, USB nach rechts. Danach den Deckel aufdrücken.
6. **Grundplatte** mit doppelseitigem Klebeband aufkleben. Die beiden Lichtöffnungen und die Rastzunge unten rechts frei lassen.
7. **Hauptteil** von rechts einschieben, bis es einrastet.

### LDRs messen

Multimeter auf Widerstand stellen. Die LDRs sind noch nicht mit dem D1 mini verbunden. Pro Messung etwa 30 s warten.

| Messung | LDR | Zustand | Ergebnis |
|---|---|---|---|
| 1 | Grün | auf der Therme, grüne LED leuchtet | Hellwert Grün |
| 2 | Rot | auf der Therme, rote LED ist aus | Dunkelwert Rot |
| 3 | Rot | eigene rote LED vor der Lichtöffnung | ungefährer Hellwert Rot |
| 4 | Grün | Lichtöffnung abgedeckt | Dunkelwert Grün |

„OL“ bedeutet, dass der Wert über dem Messbereich liegt. Im Dunkeln ist das normal.
Messung 3 ist nur eine Näherung, weil die rote LED der Therme heller oder dunkler sein kann.
