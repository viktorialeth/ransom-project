# Projekt — individuell inlämningsuppgift

Enligt kursplan 2026 examineras **LR 5–7 med en individuell inlämningsuppgift (IG/G/VG)**.
Detta är den enda vägen till VG.

Basen är **RANSOM!** från 2025 — en sammanhängande berättelse (ransomware-attack mot
"Anaconda Industries") i 4 deluppgifter.

| Del | Uppgift | Tekniker | Täcker |
|---|---|---|---|
| `uppgift-1/` | Dekryptera meddelande (omvänt alfabet) | strängar, `string`, hjälpfunktioner | LR6 |
| `uppgift-2/` | Läs `access.log`, hitta ID:n som lämnade kl 13–18 | filläsning, `readlines()`, filtrering | LR3, LR6 |
| `uppgift-3/` | Läs `tracking.json`, hitta datorn som är ensam | `json`, listor, hjälpfunktion, flyttalsjämförelse, felhantering (`raise`, `pytest.raises`) | LR6 |
| `uppgift-4/` | Koppla `users.yml` + `rooms.csv` → hitta skyldig | `pyyaml` (`uv add`), `csv`, slicing, tester | LR7 |

Varje deluppgift är ett fristående uv-projekt: `pyproject.toml` + `uppgift.md` +
`solution.py` (skelett med `def solution(...)` och `test_*`) + datafiler. Tester körs med
`uv run pytest solution.py`.

- `instruktioner.md` — övergripande instruktioner (från 2025).
- `getting-started.ipynb` — interaktiv kom-igång-guide (engelska). Lämnas ut **tillsammans
  med del 1**, bredvid `uppgift-1/`. Vad `solution.py` är, hur man kör från VS Code och
  terminal, vad `assert` och `pytest` gör, hur man läser en testrapport, hela arbetsflödet,
  vanliga fel. Svarar på de frågor tidigare års elever fastnade på. Ingen egen projektfil —
  körs med `uv run --with jupyter jupyter lab getting-started.ipynb` (samma mönster som
  `just lab`). De körbara cellerna läser bara filer och kör tester i `uppgift-1/`.
- `facit/` — referenslösningar (`facit/uppgift-N/`, tre per deluppgift som simulerar
  studenter på olika nivå) + `Faker`-baserade generatorskript (`facit/datagenerering/`).
  Lämnas aldrig ut. Se `facit/README.md`.

## Att göra (innehåll)

- [x] `instruktioner.md`: betygsregeln är nu G = uppgift 1–3, VG = alla fyra (2025: "1 + minst en
      av 2 eller 3"). `../docs/betygskriterier.md` (öppen betygsmatris) är ännu inte avstämd.
- [ ] **LR7-glapp:** ingen deluppgift hämtar data från ett riktigt API (del 4 är fil-baserad).
      Överväg ny/ändrad deluppgift som anropar ett enkelt API.
- [ ] Gör README/docstrings/kravbeskrivning till uttalade betygskrav (nytt kursplanemoment).
- [ ] Konkretisera G kontra VG per deluppgift.
- [ ] `facit/`: sätt ihop en enda deterministisk datagenerator (idag hårdkodar
      `datagenerering/users-yml.py` de misstänktas access medan `rooms-csv.py` slumpas —
      se `facit/README.md`).
- [ ] Bekräfta med läraren: behåll RANSOM-temat eller nytt scenario?

Gjort i fork-städningen: deadline-datum och "IT-Säkerhet 2026" i `instruktioner.md`;
arbetsgången bytt från `uv venv` till `uv sync`/`uv run` (matchar onboarding);
`facit/README.md` skriven; demofilerna `csv-read.py` och `mydata.csv` borttagna,
`csv-write.py` → `generera-rooms-csv.py`. Facit omstrukturerat: `facit/uppgift-N/`
med tre nivå-lösningar per deluppgift (`1-nyborjare`, `2-annan-bakgrund`,
`3-van-nyborjare`), generatorkoden utbruten till `facit/datagenerering/`.
