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
| `uppgift-4/` | Hämta `users.json` från en gist (URL i `uppgift.md`), koppla med `rooms.csv` → hitta skyldig, skriv `rapport.csv` | `requests` (`uv add`), `json`, `csv`, två små klasser (`Room`, `User`), eget undantag, validering av data från nätet, typannoteringar, tester utan internet (i en egen fil, `test_solution.py`, `uv run pytest`) | LR7 (+ LR1, LR4, LR6) |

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
- [x] **LR7-glapp:** del 4 hämtar nu användarna över HTTP (`requests`, JSON i en gist) och
      examinerar LR7 direkt i projektet. Övning 4–5 i lektion 130 finns kvar som träning.
- [ ] **Gist-URL i `uppgift-4/uppgift.md`:** gisten finns och är validerad (se `facit/README.md`,
      "Gisten"), men platshållaren `<GIST-URL-HÄR>` är ännu inte ersatt. Raw-URL:en som fungerar nu
      är `https://gist.githubusercontent.com/Grokzen/11ddfa83c0f0d379d33d7abbfdd1c77e/raw`
      (filen heter `gistfile1.txt`, så `/raw/users.json` ger 404 tills den döps om). Sök: `git grep -n "GIST-URL-H"`.
- [x] **Facit uppgift 4:** `1-nyborjare/`, `2-annan-bakgrund/` och `3-van-nyborjare/` (var och en med
      `solution.py` + `test_solution.py`) är skrivna för den nya uppgiften och verifierade (2026-10-28).
- [ ] Gör README/docstrings/kravbeskrivning till uttalade betygskrav (nytt kursplanemoment).
- [ ] Konkretisera G kontra VG per deluppgift.
- [ ] `facit/`: deterministisk datagenerator. **Klart för uppgift 4**
      (`datagenerering/uppgift-4-data.py`, fast slumpfrö, kontrollerar facit-svaret själv).
      Återstår: `access-log.py` och `tracking-json.py` (uppgift 2 och 3) slumpar fortfarande.
- [ ] Bekräfta med läraren: behåll RANSOM-temat eller nytt scenario?

Gjort i fork-städningen: deadline-datum och "IT-Säkerhet 2026" i `instruktioner.md`;
arbetsgången bytt från `uv venv` till `uv sync`/`uv run` (matchar onboarding);
`facit/README.md` skriven; demofilerna `csv-read.py` och `mydata.csv` borttagna,
`csv-write.py` → `generera-rooms-csv.py`. Facit omstrukturerat: `facit/uppgift-N/`
med tre nivå-lösningar per deluppgift (`1-nyborjare`, `2-annan-bakgrund`,
`3-van-nyborjare`), generatorkoden utbruten till `facit/datagenerering/`.
