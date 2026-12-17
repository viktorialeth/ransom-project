import json
import pytest
TROSKELVARDE = 0.01
# Jag valde 0.01 (ca 1,1km) eftersom jämförelse (se README.md) med olika tröskelvärden 
# visade att 0.0001 gav 15 ensamma datorer och 1.0 gav inga ensamma datorer, valde 
# därför ett värde där emellan (som gav en ensam dator).  

def solution(path: str) -> str:
    """ 
    Funktionen läser en JSON-fil med datorers namn och position.

    Antar att JSON-filen innehåller en dictionary med namn som nyckel och position som värde, 
    där positionen är en lista i formatet [latitud, longitud]. Antar också att positioner inom
    tröskelvärdet räknas som nära och att det endast ska finnas en ensam dator. 

    Args:
        path (str): Sökvägen till JSON-filen. 
    
    Returns:
        str: Namnet på den ensamma datorn. 
    
    Raises:
        ValueError om det finns ingen eller flera ensamma datorer. 
    """
    # har_granne finns för att hålla reda på vilka datorer som har en annan dator i närheten.
    har_granne = {}
    with open(path, "r", encoding="utf-8") as fil:
        datorer = json.load(fil)
    for namn, koordinat in datorer.items():
        har_granne[namn] = False
        for jamforelse_namn, jamforelse_koordinat in datorer.items():
            if namn != jamforelse_namn and position(koordinat, jamforelse_koordinat):
                har_granne[namn] = True
                break
    # har_granne_varde behövs för att hitta datorer utan granne (värde == False).
    ensam_dator = [namn for namn, har_granne_varde in har_granne.items() if har_granne_varde == False]
    if len(ensam_dator) != 1:
        raise ValueError(f"Hittade {len(ensam_dator)} ensamma datorer, förväntade 1.")
    
    print(datorer[ensam_dator[0]]) # För att få ut den ensamma datorns position. 
    return ensam_dator[0]

# Skriv din hjälpfunktion här (med egen docstring).
def position(koordinat: list[float], jamforelse_koordinat: list[float]) -> bool:
    """
    Funktionen jämför koordinater mellan datorer och kontrollerar skillnaden med tröskelvärdet. 

    Den antar att avstånd lägre än tröskelvärdet räknas som nära. 

    Args:
        koordinat: (list[float]) - Första datorns position. 
        jamforelse_koordinat (list[float]) - Positionen för datorn som jämförs med första datorn. 
    
    Returns:
        bool: True om datorerna är nära varandra, annars False. 
    """
    skillnad_lat = abs(koordinat[0] - jamforelse_koordinat[0])
    skillnad_long = abs(koordinat[1] - jamforelse_koordinat[1])
    if skillnad_lat < TROSKELVARDE and skillnad_long < TROSKELVARDE:
        return True
    else:
        return False

print(solution("tracking.json"))

def test_solution(tmp_path) -> None:
    """Testar att funktionen solution() returnerar en sträng samt att datornamnet finns i filen."""
    namn = solution("tracking.json")
    assert type(namn) == str, "solution() should return a string"
    with open("tracking.json") as fil:
        assert namn in json.load(fil), "The name should be one of the computers in the file"

    # Ett litet exempel med en egen testfil (tmp_path är en tillfällig mapp från pytest).
    fil = tmp_path / "exempel.json"
    fil.write_text(
        json.dumps(
            {
                "a": [59.3291, 18.0681],
                "b": [59.3293, 18.0687],
                "c": [57.7089, 11.9746],
            }
        )
    )
    assert solution(str(fil)) == "c"

def test_ingen_ensam(tmp_path) -> None:
    # Här står alla datorer på samma plats, så det finns ingen stulen dator att hitta.
    # Funktionen ska inte gissa. Det här testet godtar vilket undantag som helst:
    # i dina egna tester ska du vara mer exakt.
    """Testar att ValueError kastas när ingen dator är ensam."""
    fil = tmp_path / "ingen.json"
    fil.write_text(json.dumps({"a": [59.3291, 18.0681], "b": [59.3293, 18.0687]}))
    with pytest.raises(Exception):
        solution(str(fil))

# Egna tester: skriv minst tre här (se test_solution för hur man skriver en testfil).
# 3st egna tester i den här filen betyder 3st nya funktioner och inte enbart 3st extra assert rader

def test_position() -> None:
    """Testar att position() returnerar True för nära datorer och False för datorer längre bort.""" 
    assert position([59.3291, 18.0681], [59.3292, 18.0689]) == True, "Datorerna borde räknas som nära varandra."
    assert position([59.3292, 18.0689], [59.3291, 18.0681]) == True, "Ordningen på positioner ska inte påverka resultatet." 
    assert position([59.3291, 18.0681], [59.3591, 18.0981]) == False, "Datorerna borde inte räknas som nära varandra."

def test_bada_koordinater() -> None:
    """Testar att både latitud och longitud måste vara inom tröskelvärdet för att datorerna ska räknas som nära."""
    assert position([59.3291, 18.0681], [59.3291, 19.0681]) == False, "Longituden är för långt bort."
    assert position([59.3291, 18.0681], [60.3291, 18.0681]) == False, "Latituden är för långt bort."

def test_flera_ensamma(tmp_path) -> None:
    """Testar att ValueError kastas när flera datorer är ensamma."""
    fil = tmp_path / "flera_ensamma_datorer.json"
    fil.write_text(json.dumps({
        "a": [59.3291, 18.0681],
        "b": [57.3291, 11.0681],
        "c": [55.3291, 13.0681]
    }))
    # Använder match för att kontrollera att rätt ValueError kastas (ifall jag har mer än en).
    with pytest.raises(ValueError, match="ensamma datorer"):
        solution(str(fil))

def test_troskelvarde() -> None:
    """Testar att datorer på tröskelvärdet inte räknas som nära."""
    # Använder 0.0 för att undvika små avrundningsfel när jag testar exakt på tröskelvärdet.
    assert position([0.0000, 0.0000], [0.0100, 0.0000]) == False, "Datorerna ska inte räknas som nära."

def test_koordinat_typ() -> None:
    """Testar att position är en lista och koordinaterna är flyttal."""

    position = [59.3291, 18.0681]

    assert isinstance(position, list), "Positionen måste vara en lista."
    assert all(isinstance(varde, float) for varde in position), "Koordinaterna måste vara flyttal."

def test_position_bool() -> None:
    """Testar att hjälpfunktionen position() returnerar en boolean."""

    resultat = position([59.3291, 18.0681], [60.3291, 18.0681])

    assert isinstance(resultat, bool), "Hjälpfunktionen måste returnera en boolean."