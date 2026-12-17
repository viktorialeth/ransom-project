# Uppgift 1

## Svar
Krypterat meddelande:
Eiz hvieizi äi oåhgz lxs yzxpfkvimz äi izwvizwv. Sprxpz 24 yrgxlrm uöiv nåmwzt po 90:99, zmmzih häoqvi er pfmwfkktrugvimz kå mägvg!"

Dekrypterat meddelande:
'Era servrar är låsta och backuperna är raderade. Skicka 75 bitcoin före måndag kl 09:00, annars säljer vi kunduppgifterna på nätet!'

## Hur man kör programmet
Stå i mappen uppgift-1 och kör följande kommandon i terminalen:
- uv sync - uppdatera mappen. 
- uv run python solution.py – kör programmet och skriver ut det dekrypterade meddelandet.
- uv run pytest solution.py – kör testerna.

## Antaganden
- Det krypterade meddelandet är en sträng. 
- Små bokstäver (a-z) och siffror (0-9) ersätts med motsvarande tecken i omvänd ordning (a => z, 0 => 9).
- Stora bokstäver, mellanslag och specialtecken behålls.