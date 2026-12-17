def solution(path: str) -> list[str]:
    """ 
    Funktionen läser en loggfil från sökvägen path och hittar ID för personer som lämnat (out)
    datorhallen den 14:e mellan klockan 13 och 18. 

    Antar att raden i loggfilen innehåller fyra delar (datum, tid, riktning, id), datum och tid
    är heltal samt att riktning är en sträng. 

    Args:
        path (str): Sökvägen till loggfilen.
    
    Returns:
        list[str]: En lista med unika ID:n.
    """
    resultat = []
    with open(path, "r", encoding="utf-8") as fil: 
        rader = fil.readlines()
        for rad in rader:
            delar = rad.split()
            dag = int(delar[0])
            tid = int(delar[1])
            riktning = delar[2]
            if dag == 14 and 13 <= tid <= 18 and riktning == "out":
                if delar[3] not in resultat:
                    resultat.append(delar[3])
    return resultat

print(solution("access.log"))

def test_solution(tmp_path) -> None:
    """Testar att loggfilens ID:n har rätt format."""
    ids = solution("access.log")
    assert len(ids) > 0, "No ID:s returned"
    assert all(type(id) == str for id in ids), "Not a string"
    assert all(len(id) > 4 for id in ids), "ID should contain at least 4 characters"
    assert all(id.isalnum() for id in ids), "ID should only contain letters a-z or numbers"
    assert len(ids) == len(set(ids)), "Dubbletter av ID:n hittades."

    # Ett litet exempel med en egen testfil (tmp_path är en tillfällig mapp från pytest).
    fil = tmp_path / "exempel.log"
    fil.write_text("14 14 out id001\n14 14 in id002\n")
    assert solution(str(fil)) == ["id001"]

    # En blandad logg.
    fil = tmp_path / "blandad.log"
    fil.write_text(
        "14 12 out id010\n"
        "14 13 out id011\n"
        "14 14 in id012\n"
        "14 15 out id013\n"
        "13 15 out id014\n"
        "14 17 out id013\n"
        "1 14 out id015\n"
        "14 18 out id012\n"
        "14 19 out id016\n"
    )
    assert sorted(solution(str(fil))) == ["id011", "id012", "id013"]

# Egna tester: skriv minst tre här (se test_solution för hur man skriver en testfil).
def test_tom_logg(tmp_path) -> None:
    """Testar att en tom loggfil ger en tom lista."""

    fil = tmp_path / "tom.log"
    fil.write_text("")

    assert solution(str(fil)) == [], "En tom loggfil ska ge en tom lista."

def test_fel_dag(tmp_path) -> None:
    """Testar att ID:n från andra dagar än 14:e inte tas med."""

    fil = tmp_path / "fel_dag.log"
    fil.write_text("13 15 out id001\n15 16 out id002\n")

    assert solution(str(fil)) == [], "ID:n från fel dagar ska inte tas med."

def test_fel_tid(tmp_path) -> None:
    """Testar att ID:n från fel tider (utanför 13-18) inte tas med."""

    fil = tmp_path / "fel_tid.log"
    fil.write_text("14 12 out id001\n14 19 out id002\n")

    assert solution(str(fil)) == [], "ID:n från fel tider ska inte tas med."

def test_resultat_lista(tmp_path) -> None:
    """Testar att resultatet är en lista."""

    fil = tmp_path / "test.log"
    fil.write_text("14 15 out id001\n")

    resultat = solution(str(fil))

    assert type(resultat) == list, "Resultatet måste vara en lista."

def test_id_borjar_med_id() -> None:
    """Testar att alla ID:n börjar med 'id'."""

    ids = solution("access.log")

    assert all(id.startswith("id") for id in ids), "Alla ID:n måste börja med 'id'."