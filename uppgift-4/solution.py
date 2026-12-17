import csv
import requests

# Svaret från uppgift 2: ID:na som lämnade datorhallen den 14:e mellan kl 13 och 18.
SUSPECTS: list[str] = ['id001', 'id009', 'id007', 'id015']

# Svaret från uppgift 3: namnet på den stulna datorn.
COMPUTER: str = "makar"

# Skriv URL-konstanten här (se uppgift.md).
# Använder Raw-URL:en istället för Gist-länken för att hämta
# filens innehåll direkt, utan GitHubs webbsida och HTML-kod.
url = "https://gist.githubusercontent.com/Grokzen/11ddfa83c0f0d379d33d7abbfdd1c77e/raw/aafbe6fce8a47e80edfe45e464791f7b66607fb7/gistfile1.txt"

# Skriv dina klasser här: Room, User och NoUniqueCulpritError.
# Alla klasser, funktioner och metoder ska ha typannoteringar och en egen docstring.
class Room:
    """
    Klassen skapar ett Room-objekt för att kontrollera och spara information om rum. 
    
    Parameter:
        name (str): innehåller rummets namn i formatet room-floor-number.
    
    Returns:
        Room: ett objekt med attributen name, floor och number. 
        str: Rummets namn (via __str__).
        bool: True/False om två Room-objekt har samma värde (via __eq__).
    
    Antaganden:
        Rumsnamnet följer formatet room-floor-number.
        Våning och rumsnummer är positiva heltal.
    
    Raises:
        ValueError: om namnet har fel format eller ogiltiga nummer. 
    """
    def __init__(self, name: str) -> None:
        """Skapar ett Room-objekt och delar upp namnet i våning (floor) och rumsnummer (number)."""
        self.name = name
        delar = name.split("-")
        if len(delar) != 3 or delar[0] != "room" or not delar[1].isdigit() or not delar[2].isdigit():
            raise ValueError("Ogiltigt rumsnamn")
        self.floor = int(delar[1])
        self.number = int(delar[2])
        if self.floor < 1 or self.number < 1:
            raise ValueError("Våning och rumsnummer måste vara större än 0")
    def __str__(self) -> str:
        """Returnerar rummets namn som en sträng."""
        return self.name
    def __eq__(self, other: object) -> bool:
        """Jämför två Room-objekt och returnerar True om de har samma namn, annars False."""
        if not isinstance(other, Room):
            return NotImplemented
        return self.name == other.name

class User:
    """ 
    Klassen skapar ett User-objekt för att kontrollera behörigheter till olika rum. 

    Parametrar:
      id (str): användarens unika ID. 
      name (str): användarens namn. 
      access (str): vilka rum användaren har behörighet till. 

    Returns:
        User: ett objekt med name och id (som sträng). 
        bool: True/False om user har tillgång till ett rum. 
    
    Antaganden:
        Varje användare har ett unikt ID.
        Access-koden innehåller en siffra per rum (0 eller 1).
    
    Raises:
        ValueError: om rummet inte finns med i listan, eller om access-koden för en user inte har rätt längd. 
    """
    def __init__(self, id: str, name: str, access: str) -> None:
        """Skapar ett User-objekt med användarens ID (id), namn (name) och behörighetskod (access)."""
        self.id = id
        self.name = name
        self.access = access
    def __str__(self) -> str:
        """Returnerar användarens namn och ID som en sträng."""
        return f"{self.name} ({self.id})"
    def has_access(self, room: Room, rooms: list[Room]) -> bool:
        """Kontrollerar om användaren har behörighet till rummet och kastar ValueError vid ogiltiga uppgifter."""
        if room not in rooms:
            raise ValueError("Rummet finns inte i listan")
        # Förhindrar att en access-kod används om den inte motsvarar antalet rum.
        if len(self.access) != len(rooms):  
            raise ValueError("Fel längd på access-koden")
        index = 0
        for r in rooms:
            if (r.floor, r.number) < (room.floor, room.number):
                index += 1
        # Använder index för att avgöra om användaren har behörighet till målrummet.
        return self.access[index] == "1"

class NoUniqueCulpritError(Exception):
    """Kastas när ingen eller flera misstänkta kan pekas ut som skyldig."""
    pass
    
def parse_users(data: list[dict]) -> list[User]:
    """
    Funktionen kontrollerar att användardatan i JSON-filen har rätt struktur, och 
    omvandlar sedan dictionaryn till User-objekt i en lista. 

    Parameter:
        data (list[dict]): lista med användardata från JSON-filen. 

    Returns:
        list[User]: en lista med user-objekt, i formen: User(user"id", user"name", user"access").

    Antaganden:
        Datan ska vara en lista med dictionaries.
        Varje användare ska ha id, name och access som strängar.
        Access-koden ska endast innehålla 0 och 1.
    
    Raises:
        ValueError: om datan inte är en lista, om den inte innehåller nycklarna id, name och 
        access, om nycklarna inte är en sträng samt om access-koden innehåller andra siffror än 0 och 1.
    """
    if not isinstance(data, list):
        raise ValueError("Datan måste vara en lista")
    users = []
    for user in data:
        if not isinstance(user, dict):
            raise ValueError("Användardatan måste vara en dictionary")
        for key in ("id", "name", "access"):
            if key not in user:
                raise ValueError(f"Användaren saknar {key}")
            if not isinstance(user[key], str):
                raise ValueError(f"{key} måste vara en sträng")
        if any(tecken not in "01" for tecken in user["access"]):
            raise ValueError("Access får bara innehålla 0 och 1")
        ny_user = User(user["id"], user["name"], user["access"])
        users.append(ny_user)
    return users

def load_rooms(path: str) -> dict[str, Room]:
    """
    Funktionen tar emot en filsökväg och skapar en dictionary (computer_rooms), 
    som kopplar varje dator till rummet där den finns. 

    Parameter:
      path (str): sökvägen till CSV-filen med information om datorer och rum. 

    Returns:
        dict[str, Room]: en dictionary med datorns namn som nyckel och dess Room som värde.

    Antaganden:
        CSV-filen innehåller kolumnerna Computer och Room.
        Varje dator har ett unikt namn och tillhör ett rum.

    Raises:
        FileNotFoundError om CSV-filen inte finns.
        KeyError om kolumnen "Computer" eller "Room" saknas. 
        ValueError om ett rumsnamn är ogiltigt när Room(rum) skapas.
    """
    computer_rooms = {}
    with open(path, "r", encoding="utf-8") as fil:
        # Läser CSV-filen som dictionaries för att kunna hämta dator och rum via kolumnnamnen.
        lasare = csv.DictReader(fil)
        for rad in lasare:
            dator = rad["Computer"]
            rum = rad["Room"]
            computer_rooms[dator] = Room(rum)
    return computer_rooms

def find_culprit(suspects: list[str], computer: str, users: list[User], computer_rooms: dict[str, Room]) -> User:
    """
    Funktionen identifierar den skyldige genom att kontrollera vilken av 
    de misstänkta som har tillgång till rummet där den stulna datorn finns.

    Parametrar:
        suspects (list[str]): lista med id för suspects från uppgift 2. 
        computer (str): namnet på den stulna datorn från uppgift 3.
        users (list[User]): en lista med user-objekt, i formen: User(user"id", user"name", user"access").
        computer_rooms (dict[str, Room]): en dictionary med information om datorers namn och rum.

    Returns:
        User: den skyldige som har behörighet till rummet. 
    
    Antaganden:
        Den stulna datorn finns i computer_rooms.
        Alla rum finns representerade i computer_rooms.
        Användarnas access-koder motsvarar byggnadens rum.
        Den skyldige finns bland de misstänkta och har behörighet till rummet.
    
    Raises:
        NoUniqueCulpritError: om ingen eller flera misstänkta kan pekas ut som skyldig. 
    """
    rum = computer_rooms[computer]     
    rooms = []
    for room in computer_rooms.values():
        if room not in rooms:
            rooms.append(room)
    skyldiga = []
    for user in users:
        if user.id in suspects:
            if user.has_access(rum, rooms):
                skyldiga.append(user)
    if len(skyldiga) != 1:
        raise NoUniqueCulpritError(f"Hittade {len(skyldiga)} möjliga skyldiga, förväntade exakt 1.")
    return skyldiga[0]

def write_report(path: str, suspects: list[str], computer: str, users: list[User], computer_rooms: dict[str, Room]) -> None:
    """
    Funktionen skapar en CSV-rapport över de misstänkta och visar vilka som har 
    tillgång till rummet där den stulna datorn finns.

    Parametrar:
        path (str): sökvägen till CSV-filen som ska skapas ("rapport.csv"). 
        suspects (list[str]): lista med id för suspects från uppgift 2.
        computer (str): namnet på den stulna datorn från uppgift 3.
        users (list[User]): en lista med user-objekt, i formen: User(user"id", user"name", user"access").
        computer_rooms (dict[str, Room]): en dictionary med information om datorers namn (nyckel) och rum (värde).
    
    Returns:
        None: skapar istället en csv-fil med de misstänktas uppgifter och behörigheter. 
    
    Antaganden:
        Den stulna datorn finns i computer_rooms.
        Alla misstänkta ID:n motsvarar användare i users.
        Användarnas access-koder motsvarar byggnadens rum.

    Raises:
        KeyError: om datorn saknas i computer_rooms.
        ValueError: om rummet saknas eller access-koden har fel längd.
    """
    rum = computer_rooms[computer]
    rooms = []
    for room in computer_rooms.values():
        if room not in rooms:
            rooms.append(room)
    with open(path, "w", newline="", encoding="utf-8") as fil:
        writer = csv.writer(fil)
        writer.writerow(["id", "namn", "access", "status"])
        for suspect_id in suspects:
            for user in users:
                if user.id == suspect_id:
                    if user.has_access(rum, rooms):
                        status = "har access"
                    else:
                        status = "saknar access"
                    writer.writerow([user.id, user.name, user.access, status])

# Skriv din funktion som hämtar användarna från webben här.
def collect_users() -> list[User]:
    """
    Funktionen hämtar användardata från webben (Github), omvandlar JSON till Python-data
    och kontrollerar datan innan User-objektet skapas. 
    
    Parametrar:
        Inga parametrar, använder istället variabeln url med länk till Github-sidan. 

    Returns:
        list[User]: en lista med användarobjekt från Github-sidan (JSON-fil).  
    
    Antaganden:
        URL:en leder till en JSON-fil med korrekt användardata.
        Datan följer den struktur som parse_users() förväntar sig.
    
    Raises:
        RuntimeError: om datan inte hämtas från webben inom 10 sekunder, tex pga nätverksfel eller HTTP-felkod. 
        ValueError: kan uppstå om JSON-datan är ogiltig eller om parse_users() upptäcker fel i användardatan. 
    """
    try:
        svar = requests.get(url, timeout=10)
        svar.raise_for_status()
        data = svar.json()
    # Fångar fel som uppstår vid HTTP-anropet.
    except requests.exceptions.RequestException as e:
        raise RuntimeError("Kunde inte hämta användarna från webben") from e
    return parse_users(data)

def solution() -> str:
    """
    Funktionen hämtar användare, rumsinformation, skapar rapporten (rapport.csv) 
    och identifierar den skyldige. 

    Parametrar:
        Inga parametrar. 

    Returns:
        str: en sträng med namnet på den skyldige. 
    
    Antaganden:
        rooms.csv finns och innehåller korrekt rumsinformation.
        SUSPECTS och COMPUTER innehåller resultaten från uppgift 2 och 3.
        Användardatan från GitHub är tillförlitlig.
        Exakt en misstänkt har behörighet till rummet.

    Raises:
        RuntimeError om användardatan inte kan hämtas från webben (från collect_users).
        ValueError: om användar- eller rumsdatan är ogiltig (från Class Room, Class User och parse_users).
        KeyError: om den stulna datorn saknas i computer_rooms (från find_culprit).
        NoUniqueCulpritError: om ingen eller flera misstänkta har tillgång till rummet (från find_culprit).
    """
    users = collect_users()
    computer_rooms = load_rooms("rooms.csv")
    write_report("rapport.csv", SUSPECTS, COMPUTER, users, computer_rooms)
    skyldig = find_culprit(SUSPECTS, COMPUTER, users, computer_rooms)
    return skyldig.name

# Testerna ligger i test_solution.py. Kör dem med: uv run pytest

print(solution())