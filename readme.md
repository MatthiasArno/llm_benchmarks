<!-- Automatisch erzeugt von build.py. Änderungen bitte in build.py oder BENCHMARK/benchmark.toml vornehmen. -->

# LLM-Benchmarks

Praxisnahe Aufgaben für Sprachmodelle, in der Cloud und lokal, mit allen Ergebnissen zum Ansehen.

| Benchmark | Aufgabe | Läufe | Modelle | Bestes Ergebnis | Stand |
|---|---|--:|--:|---|---|
| [**Muldetour**](muldetour/readme.md) | Aus 82 Fotos einer Radreise eine Übersichtsseite mit Karte und Bildbeschreibungen erstellen | 14 | 5 | [Opus5.5](muldetour/ergebnisse/lauf-01.pdf) (11/11) | 24.12.2026 |

## Erweitern

**Neuer Lauf:** Ergebnis als PDF in `<benchmark>/ergebnisse/` ablegen, eine Zeile in `<benchmark>/laeufe.csv` ergänzen, dann:

```sh
python3 build.py
```

**Neuer Benchmark:** Ordner nach dem Vorbild von `muldetour/` anlegen (`benchmark.toml`, `laeufe.csv`, `prompts/`, `ergebnisse/`) und `build.py` ausführen. Der Benchmark erscheint dann automatisch in der Tabelle oben.

Das Skript erzeugt alle `readme.md`-, `chart.svg`- und `chart.html`-Dateien neu. Es braucht Python ab 3.11 und keine weiteren Pakete.

**Interaktives Chart:** GitHub Pages für das Repository aktivieren (Branch `main`, Ordner `/`), die Adresse in `config.toml` eintragen und `build.py` ausführen.
