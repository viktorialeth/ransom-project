# Uppgift 4

# Svar
Den skyldige är Robert Bennett.

# Hur man kör programmet
I terminalen, stå i mappen uppgift-4.
- Köra programmet: uv run python solution.py
- Köra testerna: uv run pytest, uv run pytest -v -s (för att se print())

# Analys och antaganden
1. Vilka antaganden gör din kod om byggnaden och om `rooms.csv`? Vad händer om ett nytt rum läggs till mitt i byggnaden, men användarnas koder inte uppdateras?

Antaganden:
- Rooms.csv - Raderna ligger inte i någon särskild ordning, varje rum har minst en dator, rummen har unika namn i formen rum-våning-nummer, rum är alltid "room", våning och nummer är heltal större än 0. 

Nytt rum läggs till:
I "def has_access" kontrollerar jag antalet rum = längden på accesskoden (if len(self.access) != len(rooms):), 
så om ett nytt rum läggs till utan att accesskoden uppdateras kastas ValueError: "Fel längd på access-koden". 

Andra antaganden:
- Datorer: Varje dator har ett unikt namn och är kopplad till ett rum åt gången. Flera datorer kan finnas i samma rum.
- Användare: Varje användare har ett unikt ID, namn och en access-kod.
- Access-koder: Innehåller endast 0 och 1 och en siffra per rum. 
- JSON-data: URL leder till en JSON-fil med en lista av användare som innehåller en dictionary med nycklarna id, name och access. 
- suspects: ID från uppgift 2 finns bland användarna i JSON-filen.
- computer: Datorn från uppgift 3 finns i rooms.csv.
- Identifiering: Den skyldige antas finnas bland de misstänkta och vara den enda som har behörighet till rummet där datorn finns.

2. Datan kommer från internet. Vad kan gå fel, och vilka av sakerna hanterar
din kod? Varför är `timeout` och kontrollen av datan viktiga i just ett säkerhetsärende?

Det som kan gå fel är att jag inte kan nå webbsidan, till exempel att nätverket inte fungerar (bland annat pga ingen/dålig internetanslutning, DNS-fel, Timeout, brandväggsregel osv), att URL:en är felaktig, ett HTTP fel (bland annat pga fel rättigheter eller att för många förfrågningar har skickats) eller att JSON-datan är felaktig (bland annat att datan har ändrats till ett annat format).  

Hur min kod hanterar felen:
- Nätverksfel: requests.get() upptäcker anslutningsproblem, except requests.exceptions.RequestException fångar felen och timeout=10 begränsar väntetiden.
- Felaktig url: requests.get() kan ge ett anslutningsfel om url är felaktig och raise_for_status() ger till exempel HTTP 404 om filen inte finns.
- HTTP-fel: raise_for_status() ger ett HTTPError som except fångar upp, som sedan omvandlas till RuntimeError med mitt felmeddelande "Kunde inte hämta användarna från webben". 
- Felaktig JSON-data: svar.json() är en metod från biblioteket requests och tolkar automatiskt att datan som JSON, och om det inte stämmer kommer felmeddelande "JSONDecodeError". I parse_users kontrollerar jag att datan har rätt struktur och kastar ValueError om fel i strukturen hittas. 

I ett säkerhetsärende är det viktigt med Timeout och kontroll av data för att säkerställa att man drar slutsatser utifrån rätt information, så att rätt person pekas ut som skyldig. Utan Timeout kan programmet dessutom låsa sig om det till exempel uppstår ett nätverksfel, vilket gör min process mindre effektiv. 