#!/usr/bin/env python3
"""Erzeugt readme.md, chart.svg und chart.html aus laeufe.csv und benchmark.toml.

Aufruf: python3 build.py   (Python ab 3.11, keine weiteren Pakete nötig)
"""
import csv
import sys
import tomllib
from collections import defaultdict
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HINWEIS = "<!-- Automatisch erzeugt von build.py. Änderungen bitte in {} vornehmen. -->\n\n"
FARBEN = {"Cloud": "#2370cd", "Lokal": "#c9500f"}
FORMEN = ["kreis", "quadrat", "raute", "sechseck"]  # Reihenfolge wie [[prompts]]


def laden(ordner):
    b = tomllib.loads((ordner / "benchmark.toml").read_text("utf-8"))
    b["ordner"] = ordner.name
    b["max"] = sum(len(k["stufen"]) - 1 for k in b["kriterien"])
    prompts = [p["name"] for p in b["prompts"]]
    if len(prompts) > len(FORMEN):
        sys.exit(f"{ordner.name}: höchstens {len(FORMEN)} Prompts, sonst FORMEN erweitern")
    for p in b["prompts"]:
        if not (ordner / "prompts" / p["datei"]).is_file():
            sys.exit(f"{ordner.name}: Prompt-Datei fehlt: {p['datei']}")
    with open(ordner / "laeufe.csv", encoding="utf-8", newline="") as f:
        b["laeufe"] = list(csv.DictReader(f))
    for r in b["laeufe"]:
        wo = f"{ordner.name}, Lauf {r['lauf']}"
        for k in b["kriterien"]:
            r[k["spalte"]] = int(r[k["spalte"]])
            if not 0 <= r[k["spalte"]] < len(k["stufen"]):
                sys.exit(f"{wo}: ungültige Punktzahl bei {k['name']}")
        if r["prompt"] not in prompts:
            sys.exit(f"{wo}: unbekannter Prompt {r['prompt']}")
        if r["betrieb"] not in FARBEN:
            sys.exit(f"{wo}: betrieb muss Cloud oder Lokal sein")
        r["link"] = f"ergebnisse/{r['ergebnis']}"
        if not (ordner / r["link"]).is_file():
            sys.exit(f"{wo}: Datei fehlt: {r['link']}")
        r["summe"] = sum(r[k["spalte"]] for k in b["kriterien"])
        r["param"] = float(r["parameter_mrd"]) if r["parameter_mrd"] else None
        r["param_text"] = f"{r['param']:g}B" if r["param"] else "unbekannt"
        r["form"] = FORMEN[prompts.index(r["prompt"])]
    return b


def marke(form, x, y, farbe, r=15):
    stil = f'fill="{farbe}" stroke="#ffffff" stroke-width="2"'
    if form == "kreis":
        return f'<circle cx="{x}" cy="{y}" r="{r}" {stil}/>'
    if form == "quadrat":
        return f'<rect x="{x-r+1}" y="{y-r+1}" width="{2*r-2}" height="{2*r-2}" rx="3" {stil}/>'
    ecken = {
        "raute": [(0, -1.3), (1.3, 0), (0, 1.3), (-1.3, 0)],
        "sechseck": [(-.6, -1), (.6, -1), (1.15, 0), (.6, 1), (-.6, 1), (-1.15, 0)],
    }[form]
    pts = " ".join(f"{x+a*r:g},{y+b*r:g}" for a, b in ecken)
    return f'<polygon points="{pts}" {stil}/>'


def chart(b):
    """Spalten = Modellgrößen aufsteigend; gleiche Werte stehen nebeneinander."""
    zellen = defaultdict(list)
    for r in b["laeufe"]:
        zellen[r["param"], r["summe"]].append(r)
    groessen = sorted({k[0] for k in zellen}, key=lambda p: (p is None, p or 0))
    slot, pro_punkt, links, oben = 126, 70, 64, 100
    breiten = [max(len(v) for k, v in zellen.items() if k[0] == g) * slot + 24 for g in groessen]
    w = max(links + sum(breiten) + 16, 780)
    unten = oben + b["max"] * pro_punkt
    h = unten + 104

    def ypos(p):
        return unten - p * pro_punkt

    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif" font-size="13">',
        f"<title>{escape(b['titel'])}: Gesamtpunktzahl nach Modellgröße</title>",
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="16" y="30" font-size="19" font-weight="600" fill="#191919">{escape(b["titel"])}: '
        "Gesamtpunktzahl nach Modellgröße</text>",
    ]
    x = 28
    for name, farbe in FARBEN.items():
        o.append(marke("kreis", x, 58, farbe, 8))
        o.append(f'<text x="{x+13}" y="62.5" fill="#444">{name}</text>')
        x += 76
    x += 14
    o.append(f'<text x="{x-8}" y="62.5" fill="#444">Prompt:</text>')
    x += 58
    for p, form in zip(b["prompts"], FORMEN):
        o.append(marke(form, x, 58, "#666666", 8))
        o.append(f'<text x="{x+14}" y="62.5" fill="#444">{escape(p["name"])}</text>')
        x += 40 + 8 * len(p["name"])
    for p in range(b["max"] + 1):
        o.append(f'<line x1="{links}" x2="{w-16}" y1="{ypos(p)}" y2="{ypos(p)}" '
                 f'stroke="{"#999" if p == 0 else "#ececec"}"/>')
        o.append(f'<text x="{links-10}" y="{ypos(p)+4.5}" text-anchor="end" fill="#666">{p}</text>')
    ym = (oben + unten) / 2
    o.append(f'<text transform="translate(20 {ym}) rotate(-90)" text-anchor="middle" fill="#444">'
             f'Gesamtpunktzahl (max. {b["max"]})</text>')
    x0 = links
    for g, breite in zip(groessen, breiten):
        mitte = x0 + breite / 2
        if x0 > links:
            strich = ' stroke-dasharray="5 4"' if g is None else ""
            farbe = "#999" if g is None else "#ececec"
            o.append(f'<line x1="{x0}" x2="{x0}" y1="{oben}" y2="{unten}" stroke="{farbe}"{strich}/>')
        name = "unbekannt" if g is None else f"{g:g}B"
        o.append(f'<text x="{mitte:g}" y="{unten+24}" text-anchor="middle" font-size="15" '
                 f'font-weight="600" fill="#191919">{name}</text>')
        for (pg, summe), gruppe in zellen.items():
            if pg != g:
                continue
            for i, r in enumerate(gruppe):
                px = mitte + (i - (len(gruppe) - 1) / 2) * slot
                py = ypos(summe)
                info = (f"Lauf {r['lauf']}: {r['modell']}, {r['param_text']} {r['quantisierung']}".rstrip()
                        + f" | {r['betrieb']}, Prompt {r['prompt']}, Think {r['think']}"
                        + f" | {summe} von {b['max']} Punkten, {r['zeit_min']} min")
                o.append(
                    f'<a href="{escape(r["link"])}" target="_blank" class="punkt" data-info="{escape(info)}" '
                    f'aria-label="{escape(info)}">'
                    f'<rect x="{px-slot/2+2:g}" y="{py-19:g}" width="{slot-4}" height="64" fill="#fff" fill-opacity="0"/>'
                    + marke(r["form"], px, py, FARBEN[r["betrieb"]])
                    + f'<text x="{px:g}" y="{py+4.5:g}" text-anchor="middle" font-weight="700" fill="#fff">{r["lauf"]}</text>'
                    + '<g text-anchor="middle" stroke="#fff" stroke-width="3" paint-order="stroke">'
                    f'<text x="{px:g}" y="{py+30:g}" font-size="12" font-weight="600" fill="#191919">{escape(r["modell"])}</text>'
                    f'<text x="{px:g}" y="{py+43:g}" font-size="11" fill="#555">{escape(r["prompt"])} · {escape(r["think"])}</text>'
                    "</g></a>")
        x0 += breite
    o.append(f'<text x="{(links+w-16)/2}" y="{unten+52}" text-anchor="middle" fill="#444">'
             "Parameter in Milliarden (B), aufsteigend; Abstände nicht maßstäblich</text>")
    o.append(f'<text x="16" y="{h-16}" font-size="12" fill="#666">'
             "Zahl im Punkt = Lauf · darunter: Modell, Prompt · Think-Level</text>")
    o.append("</svg>")
    return "\n".join(o)


def rang(b):
    return sorted(b["laeufe"], key=lambda r: (-r["summe"], int(r["zeit_min"]), int(r["lauf"])))


HTML = """<!DOCTYPE html>
<html lang="de">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titel)s – Benchmark-Chart</title>
<style>
body{margin:0;background:#fff;color:#191919;font:15px/1.5 system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
main{max-width:1100px;margin:auto;padding:20px 16px}
.chart{overflow-x:auto}
svg{display:block;max-width:100%%;min-width:760px;height:auto}
.punkt{cursor:pointer;outline:none}
.punkt:hover>:nth-child(2),.punkt:focus-visible>:nth-child(2){stroke:#191919}
#tip{position:fixed;display:none;max-width:280px;background:#191919;color:#fff;padding:8px 10px;border-radius:6px;font-size:13px;pointer-events:none;white-space:pre-line}
</style>
<main>
<p>Ein Klick auf einen Punkt öffnet das Ergebnis als PDF. Alle Zahlen stehen in der <a href="laeufe.csv">CSV-Tabelle</a>.</p>
<div class="chart">
%(svg)s
</div>
</main>
<div id="tip" role="status"></div>
<script>
const tip = document.getElementById("tip");
const zeige = (a, x, y) => {
  tip.textContent = a.dataset.info.replaceAll(" | ", "\\n");
  tip.style.display = "block";
  tip.style.left = Math.max(8, Math.min(x + 14, innerWidth - tip.offsetWidth - 8)) + "px";
  tip.style.top = Math.max(8, Math.min(y + 14, innerHeight - tip.offsetHeight - 8)) + "px";
};
const weg = () => { tip.style.display = "none"; };
document.querySelectorAll(".punkt").forEach(a => {
  a.addEventListener("pointermove", e => zeige(a, e.clientX, e.clientY));
  a.addEventListener("pointerleave", weg);
  a.addEventListener("focus", () => { const r = a.getBoundingClientRect(); zeige(a, r.right, r.top); });
  a.addEventListener("blur", weg);
});
</script>
</html>
"""


def zelle(t):
    return str(t).replace("|", "\\|") or "–"


def benchmark_readme(b, pages):
    ziel = f"{pages}/{b['ordner']}/chart.html" if pages else "chart.svg"
    ks = b["kriterien"]
    prompt = {p["name"]: f"[{p['name']}](prompts/{p['datei']})" for p in b["prompts"]}
    z = [f"# {b['titel']}\n", "[← Alle Benchmarks](../readme.md)\n", b["beschreibung"].strip() + "\n",
         f"Stand: {b['stand']}\n", "## Chart\n",
         f"[![Gesamtpunktzahl nach Modellgröße](chart.svg)]({ziel})\n"]
    if pages:
        z.append(f"**[Interaktives Chart öffnen]({ziel})**: Dort führt jeder Punkt direkt zum Ergebnis.\n")
    z.append("Ergebnisse zu den Punkten im Chart (PDF):\n")
    z += [f"{r['lauf']}. [{r['modell']} · {r['prompt']} · {r['think']}]({r['link']})" for r in b["laeufe"]]
    z += ["\n## Ergebnisse\n", "Sortiert nach Gesamtpunktzahl, bei Gleichstand nach Zeit. "
          "Ein Klick auf Lauf oder Modell öffnet das Ergebnis.\n",
          "| Lauf | Modell | Parameter | Quant. | Betrieb | Think | Prompt | Zeit (min) | "
          + " | ".join(k["name"] for k in ks) + " | Summe |",
          "|--:|---|--:|---|---|---|---|--:|" + "--:|" * len(ks) + "--:|"]
    for r in rang(b):
        z.append(f"| [{r['lauf']}]({r['link']}) | [{zelle(r['modell'])}]({r['link']}) | {r['param_text']} | "
                 f"{zelle(r['quantisierung'])} | {r['betrieb']} | {r['think']} | {prompt[r['prompt']]} | {r['zeit_min']} | "
                 + " | ".join(str(r[k["spalte"]]) for k in ks) + f" | **{r['summe']}** |")
    noten = [r for r in b["laeufe"] if r["anmerkung"]]
    if noten:
        z += ["\n### Anmerkungen\n"] + [f"- **Lauf {r['lauf']}:** {r['anmerkung']}" for r in noten]
    n = max(len(k["stufen"]) for k in ks)
    z += ["\n## Bewertung\n", f"Pro Lauf sind höchstens {b['max']} Punkte möglich.\n",
          "| Kriterium | " + " | ".join(f"{i} Punkte" if i != 1 else "1 Punkt" for i in range(n)) + " |",
          "|---|" + "---|" * n]
    for k in ks:
        z.append(f"| **{k['name']}** | " + " | ".join(k["stufen"] + ["–"] * (n - len(k["stufen"]))) + " |")
    z += ["\n## Prompts\n", "| Prompt | Beschreibung |", "|---|---|"]
    z += [f"| {prompt[p['name']]} | {p['info']} |" for p in b["prompts"]]
    z += ["\nDie Prompts sind im Original wiedergegeben, einschließlich Tippfehlern.\n",
          "Rohdaten: [laeufe.csv](laeufe.csv)"]
    return HINWEIS.format("laeufe.csv oder benchmark.toml") + "\n".join(z) + "\n"


def haupt_readme(bs):
    z = ["# LLM-Benchmarks\n", "Praxisnahe Aufgaben für Sprachmodelle, in der Cloud und lokal, "
         "mit allen Ergebnissen zum Ansehen.\n",
         "| Benchmark | Aufgabe | Läufe | Modelle | Bestes Ergebnis | Stand |", "|---|---|--:|--:|---|---|"]
    for b in bs:
        top = rang(b)[0]["summe"]
        beste = ", ".join(f"[{r['modell']}]({b['ordner']}/{r['link']})" for r in rang(b) if r["summe"] == top)
        z.append(f"| [**{b['titel']}**]({b['ordner']}/readme.md) | {b['kurz']} | {len(b['laeufe'])} | "
                 f"{len({r['modell'] for r in b['laeufe']})} | {beste} ({top}/{b['max']}) | {b['stand']} |")
    z.append("""
## Erweitern

**Neuer Lauf:** Ergebnis als PDF in `<benchmark>/ergebnisse/` ablegen, eine Zeile in `<benchmark>/laeufe.csv` ergänzen, dann:

```sh
python3 build.py
```

**Neuer Benchmark:** Ordner nach dem Vorbild von `muldetour/` anlegen (`benchmark.toml`, `laeufe.csv`, `prompts/`, `ergebnisse/`) und `build.py` ausführen. Der Benchmark erscheint dann automatisch in der Tabelle oben.

Das Skript erzeugt alle `readme.md`-, `chart.svg`- und `chart.html`-Dateien neu. Es braucht Python ab 3.11 und keine weiteren Pakete.

**Interaktives Chart:** GitHub Pages für das Repository aktivieren (Branch `main`, Ordner `/`), die Adresse in `config.toml` eintragen und `build.py` ausführen.""")
    return HINWEIS.format("build.py oder <benchmark>/benchmark.toml") .replace("<benchmark>", "BENCHMARK") + "\n".join(z) + "\n"


def main():
    pages = tomllib.loads((ROOT / "config.toml").read_text("utf-8")).get("pages_url", "").rstrip("/")
    bs = [laden(p.parent) for p in sorted(ROOT.glob("*/benchmark.toml"))]
    for b in bs:
        ordner, svg = ROOT / b["ordner"], chart(b)
        (ordner / "chart.svg").write_text(svg + "\n", "utf-8")
        (ordner / "chart.html").write_text(HTML % {"titel": escape(b["titel"]), "svg": svg}, "utf-8")
        (ordner / "readme.md").write_text(benchmark_readme(b, pages), "utf-8")
        print(f"{b['titel']}: {len(b['laeufe'])} Läufe")
    (ROOT / "readme.md").write_text(haupt_readme(bs), "utf-8")


if __name__ == "__main__":
    main()
