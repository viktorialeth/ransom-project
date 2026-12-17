# Uppgift 2

## Svar
['id001', 'id009', 'id007', 'id015']

## Hur man kör programmet
I terminalen, gå till mappen uppgift-2.
- uv sync - uppdatera mappen. 
- Köra programmet: uv run python solution.py. 
- Köra testerna: uv run pytest solution.py. 

## Antaganden
- Varje rad i access.log innehåller fyra delar: dag, tid, riktning och ID.
- Dag och tid är heltal.
- Riktningen anges som in eller out (sträng), och endast riktning = out den 14 augusti mellan kl. 13:00 och 18:59 räknas.
- Samma ID ska bara förekomma en gång i resultatet.
- ID ska innehålla minst fyra tecken och den ska börja med "id" följt av siffror.