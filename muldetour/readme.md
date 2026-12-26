<!-- Automatisch erzeugt von build.py. Änderungen bitte in laeufe.csv oder benchmark.toml vornehmen. -->

# Muldetour

[← Alle Benchmarks](../readme.md)

Die Modelle bekommen einen Ordner mit 82 Fotos einer Radreise (Vogtland – Mulde – Elbe, August 2026) und sollen daraus die letzte Seite eines Fotobuchs gestalten: eine Seite von 18 × 13 cm mit Karte, Tourverlauf und kurzen Erklärungen zu den Bildern. Dafür müssen sie GPS-Daten auslesen, Bildinhalte erkennen, Orte recherchieren und alles lesbar anordnen.

Die Originalfotos sind nicht Teil dieses Repositorys.

Stand: 24.12.2026

## Chart

[![Gesamtpunktzahl nach Modellgröße](chart.svg)](chart.svg)

Ergebnisse zu den Punkten im Chart (PDF):

1. [Opus5.5 · naive · high](ergebnisse/lauf-01.pdf)
2. [Deepseek4.1-flash · naive · high](ergebnisse/lauf-02.pdf)
3. [Qwen40:35A3B · naive · high](ergebnisse/lauf-03.pdf)
4. [Qwen3.8-flash · naive · high](ergebnisse/lauf-04.pdf)
5. [Deepseek4.1-flash · naive · high](ergebnisse/lauf-05.pdf)
6. [Deepseek4.1-flash · naive · high](ergebnisse/lauf-06.pdf)
7. [Deepseek4.1-flash · advisory · high](ergebnisse/lauf-07.pdf)
8. [Deepseek4.1-flash · advisory · high](ergebnisse/lauf-08.pdf)
9. [Deepseek4.1-flash · advisory · high](ergebnisse/lauf-09.pdf)
10. [Qwen40:35A3B · advisory · high](ergebnisse/lauf-10.pdf)
11. [Qwen40:35A3B · advisory · max](ergebnisse/lauf-11.pdf)
12. [Mistral5-nano · naive · high](ergebnisse/lauf-12.pdf)
13. [Mistral5-nano · advisory · high](ergebnisse/lauf-13.pdf)
14. [Mistral5-nano · keepgoing · high](ergebnisse/lauf-14.pdf)
15. [Mistral5-flash · naive · high](ergebnisse/lauf-15.pdf)
16. [Mistral5-flash · advisory · high](ergebnisse/lauf-16.pdf)

## Ergebnisse

Sortiert nach Gesamtpunktzahl, bei Gleichstand nach Zeit. Ein Klick auf Lauf oder Modell öffnet das Ergebnis.

| Lauf | Modell | Parameter | Quant. | Betrieb | Think | Prompt | Zeit (min) | POI | Karte | Zuordnung | Layout | Summe |
|--:|---|--:|---|---|---|---|--:|--:|--:|--:|--:|--:|
| [1](ergebnisse/lauf-01.pdf) | [Opus5.5](ergebnisse/lauf-01.pdf) | unbekannt | – | Cloud | high | [naive](prompts/prompt-naive.txt) | 28 | 3 | 3 | 3 | 2 | **11** |
| [8](ergebnisse/lauf-08.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-08.pdf) | 760B | – | Cloud | high | [advisory](prompts/prompt-advisory.txt) | 28 | 3 | 2 | 3 | 2 | **10** |
| [16](ergebnisse/lauf-16.pdf) | [Mistral5-flash](ergebnisse/lauf-16.pdf) | 422B | Q3 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 53 | 3 | 2 | 3 | 2 | **10** |
| [9](ergebnisse/lauf-09.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-09.pdf) | 760B | Q2 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 61 | 2 | 2 | 3 | 2 | **9** |
| [5](ergebnisse/lauf-05.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-05.pdf) | 760B | – | Cloud | high | [naive](prompts/prompt-naive.txt) | 15 | 3 | 2 | 2 | 1 | **8** |
| [6](ergebnisse/lauf-06.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-06.pdf) | 760B | Q2 | Lokal | high | [naive](prompts/prompt-naive.txt) | 59 | 2 | 1 | 2 | 2 | **7** |
| [7](ergebnisse/lauf-07.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-07.pdf) | 760B | Q2 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 61 | 3 | 2 | 1 | 1 | **7** |
| [2](ergebnisse/lauf-02.pdf) | [Deepseek4.1-flash](ergebnisse/lauf-02.pdf) | 760B | Q2 | Lokal | high | [naive](prompts/prompt-naive.txt) | 84 | 3 | 1 | 1 | 1 | **6** |
| [10](ergebnisse/lauf-10.pdf) | [Qwen40:35A3B](ergebnisse/lauf-10.pdf) | 35B | Q4 | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 17 | 1 | 2 | 1 | 1 | **5** |
| [15](ergebnisse/lauf-15.pdf) | [Mistral5-flash](ergebnisse/lauf-15.pdf) | 422B | Q3 | Lokal | high | [naive](prompts/prompt-naive.txt) | 46 | 2 | 1 | 1 | 1 | **5** |
| [14](ergebnisse/lauf-14.pdf) | [Mistral5-nano](ergebnisse/lauf-14.pdf) | 95B | – | Lokal | high | [keepgoing](prompts/prompt-keepgoing.txt) | 52 | 1 | 1 | 2 | 1 | **5** |
| [4](ergebnisse/lauf-04.pdf) | [Qwen3.8-flash](ergebnisse/lauf-04.pdf) | 120B | Q4 | Lokal | high | [naive](prompts/prompt-naive.txt) | 91 | 1 | 2 | 2 | 0 | **5** |
| [3](ergebnisse/lauf-03.pdf) | [Qwen40:35A3B](ergebnisse/lauf-03.pdf) | 35B | Q4 | Lokal | high | [naive](prompts/prompt-naive.txt) | 12 | 1 | 1 | 1 | 1 | **4** |
| [13](ergebnisse/lauf-13.pdf) | [Mistral5-nano](ergebnisse/lauf-13.pdf) | 95B | – | Lokal | high | [advisory](prompts/prompt-advisory.txt) | 16 | 1 | 1 | 1 | 1 | **4** |
| [11](ergebnisse/lauf-11.pdf) | [Qwen40:35A3B](ergebnisse/lauf-11.pdf) | 35B | Q4 | Lokal | max | [advisory](prompts/prompt-advisory.txt) | 17 | 1 | 1 | 1 | 1 | **4** |
| [12](ergebnisse/lauf-12.pdf) | [Mistral5-nano](ergebnisse/lauf-12.pdf) | 95B | – | Lokal | high | [naive](prompts/prompt-naive.txt) | 90 | 2 | 2 | 0 | 0 | **4** |

### Anmerkungen

- **Lauf 5:** Zeit unsicher: Lauf war unterbrochen, weil das Guthaben aufgebraucht war. Kosten 0,27 $, rund 27 Mio. Tokens (davon 25,5 Mio. Cache-Treffer)
- **Lauf 6:** Optimierte lokale Variante
- **Lauf 7:** Optimierte lokale Variante
- **Lauf 9:** Optimierte lokale Variante, zweiter Versuch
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
