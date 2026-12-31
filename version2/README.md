# Version 2 (in Planung)

Ziel: weniger loses Löten, beide LDRs analog messen, kein Streulicht von den Anzeige-LEDs.

- Controller bleibt ein D1 mini, auf Buchsenleisten gesteckt.
- Lochplatine 4 × 6 cm, quer eingebaut: links Anzeige-LEDs (vorne) und LDRs (hinten), rechts der D1 mini mit USB nach rechts. Oben und unten wird der Rand abgesägt, erst nach dem Bestückungsplan.
- LDRs: zweimal GL5528 oder die vorhandenen. Beide hängen an A0 und werden abwechselnd über D5 und D6 eingeschaltet. Der Spannungsteiler des D1 mini (ca. 320 kΩ) dient als Gegenwiderstand.

## Test auf dem Steckbrett

![Steckplan](steckplan.svg)

Firmware: [therme-test.yaml](therme-test.yaml), zeigt „Licht Rot“ und „Licht Grün“ in Volt. Hell ergibt eine hohe, dunkel eine niedrige Spannung.

Stand: Konfiguration geprüft, noch nicht kompiliert und nicht an der Hardware getestet.
