# Uppgift 3

## Svar
Namn på ensam dator: makar
Datorns position: [59.8586, 17.6391] (Uppsala).

## Tröskelvärde
Jag valde 0.01 (ca 1,1km) eftersom vid jämförelse med olika tröskelvärden visade att 0.0001 gav 15 ensamma datorer och 1.0 gav inga ensamma datorer, valde därför ett värde där emellan (som gav en ensam dator).

Min jämförelse:
for TROSKELVARDE in [0.0001, 0.0001, 0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0, 2.0]:
    try:
        print(TROSKELVARDE, solution("tracking.json"))
    except ValueError as fel:
        print(TROSKELVARDE, fel)

Resultat av jämförelse:
0.0001 Hittade 15 ensamma datorer, förväntade 1.
0.0001 Hittade 15 ensamma datorer, förväntade 1.
0.001 makar
0.005 makar
0.01 makar
0.05 makar
0.1 makar
0.5 makar
1.0 Hittade 0 ensamma datorer, förväntade 1.
2.0 Hittade 0 ensamma datorer, förväntade 1.

## Användning
I terminalen (stå i mappen uppgift-3) 
- Uppdatera mappen: uv sync
- Köra testerna: uv run pytest solution.py
- Köra programmet: uv run python solution.py

## Antaganden
- Att JSON-filen är en dictionary med namn som nyckel och position som värde, där namn är en sträng, positionen är en lista i formatet [latitud, longitud] och koordinaterna i listan är flyttal. 
- Avstånd, antingen för latituden eller longituden, lägre än tröskelvärdet räknas som nära och större än eller lika med tröskelvärdet inte räknas som nära. 
- Varje dator har ett unikt namn, och det ska endast finnas en ensam dator.  