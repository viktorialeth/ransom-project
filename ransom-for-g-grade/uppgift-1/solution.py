# Input is the encrypted ransom note
# Expected return value is a string
# Skriv din egen docstring till funktionen: vilket cipher är det, och hur fungerar det?

import string

def solution(note: str) -> str:
    """
    Dekrypterar text med Atbash-kryptering.

    Små bokstäver (a-z) och siffror (0-9) ersätts med
    motsvarande tecken i omvänd ordning (a => z, 0 => 9).
    Stora bokstäver, mellanslag och specialtecken förblir oförändrade.

    Args:
        note (str): Det krypterade meddelandet. 
    
    Returns:
        str: Det dekrypterade meddelandet.
    
    Raises:
        TypeError: Om meddelandet inte är en sträng. 
    """
    alfabet = string.ascii_lowercase
    siffror = string.digits
    # Atbash använder omvänd ordning för att ersätta tecknen.
    omvant_alfabet = alfabet[::-1]
    omvanda_siffror = siffror[::-1]

    resultat = ""

    if not isinstance(note, str):
        raise TypeError("Meddelandet måste vara en sträng.")
    
    for tecken in note:
        if tecken in alfabet:
            position = alfabet.index(tecken)
            resultat += omvant_alfabet[position]
        elif tecken in siffror:
            position = siffror.index(tecken)
            resultat += omvanda_siffror[position]
        else:
            resultat += tecken
    return resultat

print(solution("Eiz hvieizi äi oåhgz lxs yzxpfkvimz äi izwvizwv. Sprxpz 24 yrgxlrm uöiv nåmwzt po 90:99, zmmzih häoqvi er pfmwfkktrugvimz kå mägvg!"))

def test_solution() -> None:
    """Testar att dekrypteringen fungerar för olika typer av tecken."""
    assert solution('abba') == 'zyyz', "Fel vid dekryptering av små bokstäver."
    assert solution('Aoo blfi yzhv ziv yvolmt gl fh!') == 'All your base are belong to us!', "Fel vid dekryptering av en mening."
    assert solution('Eiz hvieizi äi oåhgz lxs yzxpfkvimz äi izwvizwv. Sprxpz 24 yrgxlrm uöiv nåmwzt po 90:99, zmmzih häoqvi er pfmwfkktrugvimz kå mägvg!') == 'Era servrar är låsta och backuperna är raderade. Skicka 75 bitcoin före måndag kl 09:00, annars säljer vi kunduppgifterna på nätet!', "Fel vid dekryptering av hela meddelandet."
    assert solution('') == '', "En tom sträng ska returnera en tom sträng."
    assert solution('AyCwEuGsIqKoMmOkQiSgUeWcYa') == 'AbCdEfGhIjKlMnOpQrStUvWxYz', "Stora bokstäver ska behållas och små bokstäver ska dekrypteras."
    assert solution('0123456789') == '9876543210', "Fel vid dekryptering av siffror."
    assert solution('abc@ñü123!') == 'zyx@ñü876!', "Specialtecken ska behållas oförändrade."

def test_dekryptering_tva_ganger() -> None:
    """Kontrollerar att en text återställs efter två dekrypteringar."""

    text = "Hello World!"

    krypterad = solution(text)
    dekrypterad = solution(krypterad)

    assert dekrypterad == text, "Texten ska återgå till originalet."

def test_resultat_strang() -> None:
    """Kontrollerar att resultatet är en sträng."""

    resultat = solution("abba")

    assert isinstance(resultat, str), "Resultatet måste vara en sträng."

def test_samma_langd() -> None:
    """Kontrollerar att inga tecken försvinner/läggs till vid dekryptering."""

    text = "Denna text innehåller 32 tecken!"

    assert len(solution(text)) == len(text)