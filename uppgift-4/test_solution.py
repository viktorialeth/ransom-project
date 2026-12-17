"""Tester för uppgift 4. Kör dem från den här mappen med: uv run pytest"""

import csv
import pytest

# Det som testas hämtas från din lösning i solution.py.
from solution import Room, User, find_culprit, solution, NoUniqueCulpritError, parse_users, load_rooms, write_report

# Behöver dina egna tester fler namn från solution.py? Lägg till dem i raden ovan,
# t.ex. NoUniqueCulpritError, parse_users, load_rooms eller write_report.
# Använder du pytest.raises: skriv "import pytest" här också.

# En liten exempelbyggnad som testerna använder: 2 rum på våning 1 och 3 rum på
# våning 2. Du får använda hjälpfunktionerna i dina egna tester också.
def exempelrum():
    return [
        Room("room-2-2"),
        Room("room-1-1"),
        Room("room-2-3"),
        Room("room-1-2"),
        Room("room-2-1"),
    ]

def exempelanvandare():
    return [
        User("id1", "Anna", "01000"),
        User("id2", "Bo", "00010"),
        User("id3", "Cia", "00100"),
        User("id4", "Dan", "01000"),
    ]

def exempeldatorer():
    return {
        "pc-c": Room("room-2-1"),
        "pc-a": Room("room-1-1"),
        "pc-e": Room("room-2-3"),
        "pc-b": Room("room-1-2"),
        "pc-d": Room("room-2-2"),
    }

# Färdiga tester. De fastställer hur dina klasser och funktioner ska se ut, och
# testar bara det vanliga fallet. Att de blir gröna betyder inte att lösningen är klar.

def test_room():
    room = Room("room-2-3")
    assert room.name == "room-2-3"
    assert room.floor == 2
    assert room.number == 3
    assert str(room) == "room-2-3"

def test_user():
    user = User("id900", "Anna Exempel", "01101")
    assert user.id == "id900"
    assert user.name == "Anna Exempel"
    assert user.access == "01101"
    assert str(user) == "Anna Exempel (id900)"

def test_has_access():
    # Rummen skickas in i blandad ordning: metoden får inte lita på ordningen.
    rooms = exempelrum()
    user = User("id900", "Anna Exempel", "01101")
    assert user.has_access(Room("room-1-2"), rooms) is True
    assert user.has_access(Room("room-2-2"), rooms) is False
    assert user.has_access(Room("room-2-3"), rooms) is True

def test_find_culprit():
    # pc-d står i room-2-2 (plats 3): bara id2 har en etta där.
    skyldig = find_culprit(["id1", "id2", "id3"], "pc-d", exempelanvandare(), exempeldatorer())
    assert skyldig.name == "Bo"

def test_solution():
    # Kräver internet, och att SUSPECTS och COMPUTER är ifyllda i solution.py.
    namn = solution()
    assert type(namn) == str, "solution() should return a string"
    assert len(namn) > 0, "solution() should return a name"

    with open("rapport.csv", newline="", encoding="utf-8") as fil:
        rader = list(csv.reader(fil))
    assert rader[0] == ["id", "namn", "access", "status"]
    assert len(rader) > 1, "rapport.csv should have one row per suspect"

# ---------------------------------------------------------------------------
# Dina egna tester - skriv minst fem här under.
#
# Varje test är en egen funktion vars namn börjar med test_. Fem tester är fem nya
# funktioner, inte fem extra assert-rader. Dina tester ska fungera utan internet.
#
# Förslag (välj själv, och hitta gärna på fler):
#
#   has_access     första och sista rummet i byggnaden
#   has_access     våningar med olika antal rum (t.ex. 1, 3 och 2 rum)
#   has_access     ValueError när access-koden har fel längd
#   has_access     - ValueError när rummet inte finns i byggnaden
#   Room           - ValueError när rumsnamnet inte ser ut som room-<våning>-<rum>
#   parse_users    - trasig data ger ValueError (saknad nyckel, fel typ, tecken
#                    som inte är 0 eller 1, något annat än en lista)
#   find_culprit   ingen träff ger NoUniqueCulpritError
#   find_culprit   flera träffar ger NoUniqueCulpritError
#   load_rooms     läs en liten CSV-fil som du skriver med tmp_path
#   write_report   - rubrikraden, ordningen på raderna och texten i status
#
# Tips:
#   with pytest.raises(ValueError, match="access"):   # kräver "import pytest"
#       ...
#   def test_load_rooms(tmp_path):                    # tmp_path är en tillfällig mapp
#       fil = tmp_path / "rooms.csv"
#       fil.write_text("Room,Computer\n...")
# ---------------------------------------------------------------------------

def test_find_culprit_en_skyldig():
    """Kontrollerar att rätt namn returneras om en är skyldig."""
    rum = Room("room-1-1")

    users = [
        User("id001", "Viktoria", "1"),
        User("id002", "Ann", "0")
    ]

    suspects = ["id001", "id002"]
    computer_rooms = {"makar": rum}

    skyldig = find_culprit(suspects, "makar", users, computer_rooms)

    assert isinstance(skyldig, User)
    assert skyldig.id == "id001"
    assert skyldig.name == "Viktoria"

    # För att se den skyldiga i terminalen: uv run pytest -s -v
    print(skyldig.name)

def test_find_culprit_ingen_skyldig():
    """Kontrollerar att NoUniqueCulpritError kastas när ingen misstänkt har behörighet till rummet."""
    rum = Room("room-1-1")

    users = [
        User("id001", "Viktoria", "0"),
        User("id002", "Ann", "0")
    ]

    suspects = ["id001", "id002"]
    computer_rooms = {"makar": rum}

    with pytest.raises(NoUniqueCulpritError):
        find_culprit(suspects, "makar", users, computer_rooms)

def test_find_culprit_flera_skyldiga():
    """Kontrollerar att NoUniqueCulpritError kastas när flera misstänkta har behörighet till rummet."""
    rum = Room("room-1-1")

    users = [
        User("id001", "Viktoria", "1"),
        User("id002", "Ann", "1")
    ]

    suspects = ["id001", "id002"]
    computer_rooms = {"makar": rum}

    with pytest.raises(NoUniqueCulpritError):
        find_culprit(suspects, "makar", users, computer_rooms)

def test_rapport_ingen_skyldig(tmp_path):
    """Testar att rapport skrivs även om ingen är skyldig."""
    rum = Room("room-1-1")
    users = [
        User("id001", "Viktoria", "0"),
        User("id002", "Ann", "0")
    ]
    suspects = ["id001", "id002"]
    computer_rooms = {"makar": rum}
    fil = tmp_path / "rapport.csv"

    write_report(str(fil), suspects, "makar", users, computer_rooms)
    
    with open(fil, encoding="utf-8", newline="") as f:
        assert list(csv.reader(f)) == [
            ["id", "namn", "access", "status"],
            ["id001", "Viktoria", "0", "saknar access"],
            ["id002", "Ann", "0", "saknar access"]
        ]

    with pytest.raises(NoUniqueCulpritError):
        find_culprit(suspects, "makar", users, computer_rooms)

    # För att se rapporten i terminalen: uv run pytest -s -v
    print(fil.read_text(encoding="utf-8"))

def test_rapport_flera_skyldiga(tmp_path):
    """Testar att rapport skrivs även om flera är skyldiga."""
    rum = Room("room-1-1")

    users = [
        User("id001", "Viktoria", "1"),
        User("id002", "Ann", "1")
    ]

    suspects = ["id001", "id002"]
    computer_rooms = {"makar": rum}

    fil = tmp_path / "rapport.csv"

    write_report(str(fil), suspects, "makar", users, computer_rooms)

    with open(fil, encoding="utf-8", newline="") as f:
        assert list(csv.reader(f)) == [
            ["id", "namn", "access", "status"],
            ["id001", "Viktoria", "1", "har access"],
            ["id002", "Ann", "1", "har access"]
        ]

    with pytest.raises(NoUniqueCulpritError):
        find_culprit(suspects, "makar", users, computer_rooms)
    
    # För att se rapporten i terminalen: uv run pytest -s -v
    print(fil.read_text(encoding="utf-8"))

def test_has_access_forsta_sista_rummet():
    """Kontrollerar behörigheten till första och sista rummet i byggnaden."""

    rooms = [
        Room("room-1-1"),
        Room("room-5-3")
    ]

    user = User("id001", "Viktoria", "10")

    assert user.has_access(rooms[0], rooms) == True
    assert user.has_access(rooms[-1], rooms) == False

def test_has_access_vaningar_olika_antal_rum():
    """Kontrollerar behörigheten till våningar med olika antal rum."""

    rooms = [
        Room("room-1-1"),
        Room("room-2-1"),
        Room("room-2-2"),
        Room("room-3-1"),
        Room("room-3-2"),
        Room("room-3-3"),
        Room("room-4-1"),
        Room("room-4-2"),
        Room("room-4-3"),
        Room("room-4-4"),
        Room("room-5-1"),
        Room("room-5-2"),
        Room("room-5-3"),
        Room("room-5-4"),
        Room("room-5-5")
    ]

    user = User("id001", "Viktoria", "010010101100101")

    assert user.has_access(rooms[0], rooms) == False
    assert user.has_access(rooms[6], rooms) == True
    assert user.has_access(rooms[14], rooms) == True

def test_fel_langd_access_kod():
    """Kontrollerar att acceskoden måste vara lika lång som antalet rum."""

    rooms = [
        Room("room-1-1"),
        Room("room-2-1"),
        Room("room-4-1"),
        Room("room-4-2"),
        Room("room-5-1"),
        Room("room-5-4"),
        Room("room-5-5")
    ]

    accesskod_fel = User("id001", "Viktoria", "010010101100101")
    accesskod_ratt = User("id001", "Viktoria", "0100101")

    assert (len(accesskod_fel.access) != len(rooms))
    assert (len(accesskod_ratt.access) == len(rooms))

def test_parse_users_saknad_access():
    """Kontrollerar att ValueError kastas datan saknar ett nyckel-värde par."""

    data = [
        {"id": "id001", "name": "Viktoria"}
    ]

    with pytest.raises(ValueError, match="Användaren saknar access"):
        parse_users(data)

def test_load_rooms_saknar_computer(tmp_path):
    """Kontrollerar att KeyError kastas om kolumnen Computer saknas."""

    fil = tmp_path / "rooms.csv"
    fil.write_text("Room\nroom-1-1", encoding="utf-8")

    with pytest.raises(KeyError, match="Computer"):
        load_rooms(fil)