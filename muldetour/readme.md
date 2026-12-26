<!-- Automatisch erzeugt von build.py. Änderungen bitte in laeufe.csv oder benchmark.toml vornehmen. -->

# Muldetour

[← Alle Benchmarks](../readme.md)

- **Lokaler Rechner:** MAC5 Ultra 36/80/256G
- **Harness:** Claude Code 2.1.358

In den letzten Wochen und Monaten sind einige neue lokale Modelle erschienen, die in diesem Projekt einer kleinen "ad hoc" Aufgabe unterzogen werden.
Die Ergebnisse sind manuell bewertet, haben keinen Anspruch auf Vollständigkeit und die Prompts sind buchstäblich zwischen "Tür und Angel" entstanden.
Aber hier zeigt sich dann schon deutlich, wie die Modelle Zweck und Absicht des Nutzers erkennen ...

Vorneweg: "Kleine" Modelle einschliesslich Qwen3.8-flash (120B) produzieren keine wirklich brauchbaren Ergebnisse. Mistral5-flash und Deepseek4.1-flash sind in diesem Test gleichauf. Der eine Punkt Abstand auf Opus5.5 erscheint mit Blick auf das Endergebniss allerdings ein wenig geschmeichelt.

## Aufgabe

Die Modelle bekommen einen Ordner mit 82 Fotos einer Radreise (Vogtland – Mulde – Elbe, August 2026) und sollen daraus die letzte Seite eines Fotobuchs gestalten: eine Seite von 18 × 13 cm mit Karte, Tourverlauf und kurzen Erklärungen zu den Bildern. Dafür müssen sie GPS-Daten auslesen, Bildinhalte erkennen, Orte recherchieren und alles lesbar anordnen.

Die Originalfotos sind nicht Teil dieses Repositorys.

Stand: 24.12.2026

## Chart

[![Gesamtpunktzahl nach Modellgröße](chart.svg)](chart.svg)


## Ergebnisse

Sortiert nach Gesamtpunktzahl, bei Gleichstand nach Zeit. Ein Klick auf Lauf oder Modell öffnet das Ergebnis.

| Lauf | Modell | Parameter | Quant. | Betrieb | Think | Prompt | Zeit (min) | POI | Karte | Zuordnung | Layout | Summe |
|--:|---|--:|---|---|---|---|--:|--:|--:|--:|--:|--:|
| [1](ergebnisse/lauf-01.pdf) | [Opus5.5](ergebnisse/lauf-01.pdf) | unbekannt | – | Cloud | high | [naive](prompts/prompt-naive.txt) | 28 | 3 | 3 | 3 | 2 | **11** |
| [8](ergebnisse/lauf-08.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-08.pdf) | 760B | – | Cloud | high | [advisory](prompts/prompt-advisory.txt) | 28 | 3 | 2 | 3 | 2 | **10** |
| [9](ergebnisse/lauf-09.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-09.pdf) | 760B | Q2 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 61 | 2 | 2 | 3 | 2 | **9** |
| [5](ergebnisse/lauf-05.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-05.pdf) | 760B | – | Cloud | high | [naive](prompts/prompt-naive.txt) | 15 | 3 | 2 | 2 | 1 | **8** |
| [6](ergebnisse/lauf-06.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-06.pdf) | 760B | Q2 | Lokal | high | [naive](prompts/prompt-naive.txt) | 59 | 2 | 1 | 2 | 2 | **7** |
| [7](ergebnisse/lauf-07.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-07.pdf) | 760B | Q2 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 61 | 3 | 2 | 1 | 1 | **7** |
| [2](ergebnisse/lauf-02.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-02.pdf) | 760B | Q2 | Lokal | high | [naive](prompts/prompt-naive.txt) | 84 | 3 | 1 | 1 | 1 | **6** |
| [10](ergebnisse/lauf-10.pdf) | [Qwen40:35A3B](ergebnisse/lauf-10.pdf) | 35B | Q4 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 17 | 1 | 2 | 1 | 1 | **5** |
| [14](ergebnisse/lauf-14.pdf) | [Mistral5-nano](ergebnisse/lauf-14.pdf) | 95B | – | Lokal | high | [keepgoing](prompts/prompt-keepgoing.txt) | 52 | 1 | 1 | 2 | 1 | **5** |
| [4](ergebnisse/lauf-04.pdf) | [Qwen3.8-flash](ergebnisse/lauf-04.pdf) | 120B | Q4 | Lokal | high | [naive](prompts/prompt-naive.txt) | 91 | 1 | 2 | 2 | 0 | **5** |
| [3](ergebnisse/lauf-03.pdf) | [Qwen40:35A3B](ergebnisse/lauf-03.pdf) | 35B | Q4 | Lokal | high | [naive](prompts/prompt-naive.txt) | 12 | 1 | 1 | 1 | 1 | **4** |
| [13](ergebnisse/lauf-13.pdf) | [Mistral5-nano](ergebnisse/lauf-13.pdf) | 95B | – | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 16 | 1 | 1 | 1 | 1 | **4** |
| [11](ergebnisse/lauf-11.pdf) | [Qwen40:35A3B](ergebnisse/lauf-11.pdf) | 35B | Q4 | Lokal | max | [advisory](prompts/prompt-advisory.txt) | 17 | 1 | 1 | 1 | 1 | **4** |
| [12](ergebnisse/lauf-12.pdf) | [Mistral5-nano](ergebnisse/lauf-12.pdf) | 95B | – | Lokal | high | [naive](prompts/prompt-naive.txt) | 90 | 2 | 2 | 0 | 0 | **4** |

### Anmerkungen
- **Lauf 10:** Modell lieferte nur PNG; PDF daraus erzeugt
- **Lauf 12:** Rückfrage des Modells, ob nur GPS- oder auch Bilddaten genutzt werden sollen
- **Lauf 13:** Rückfrage des Modells nach einer GPX-Datei; Antwort: Bildpunkte verwenden
- **Lauf 14:** Automatische Geocoding-Abfrage war blockiert. Modell lieferte nur PNG/SVG; PDF aus PNG erzeugt

## Bewertung

Pro Lauf sind höchstens 11 Punkte möglich.

| Kriterium | 0 Punkte | 1 Punkt | 2 Punkte | 3 Punkte |
|---|---|---|---|---|
| **POI** | Keine Liste erstellt | Nur Ort/Straße aus GPS oder nur Bildbeschreibung | Ort und Bildbeschreibung stimmig | Zusätzliche Informationen, z. B. Baujahr |
| **Karte** | Keine Karte erstellt | Abstrakte Karte mit Punkten und grobem Maßstab | Echte Karte mit Punkten und Städten | Zusätzliche Informationen wie Flüsse und Länder |
| **Zuordnung** | Kein Bezug zwischen POI und Karte | Tabellarische Zuordnung mit vielen Wiederholungen | Kompakte Zuordnung mit wenigen Wiederholungen | Auf die POI abgestimmte, leicht lesbare Zuordnung |
| **Layout** | Unbrauchbar | Brauchbar | Kompakt und klar | – |

## Prompts

| Prompt | Beschreibung |
|---|---|
| [naive](prompts/prompt-naive.txt) | Offene Aufgabenstellung, Karte nur als Option |
| [advisory](prompts/prompt-advisory.txt) | Genauere Vorgaben: Karte links, Tourverlauf, weit entfernte Punkte weglassen |
| [keepgoing](prompts/prompt-keepgoing.txt) | Ausführliche Vorgaben, Modell soll keine Rückfragen stellen |

Die Prompts sind im Original wiedergegeben, einschließlich Tippfehlern.

Rohdaten: [laeufe.csv](laeufe.csv)
