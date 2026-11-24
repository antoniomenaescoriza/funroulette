# FunRoulette – Projektrapport

## Inledning och projektmål

Jag har utvecklat en webbapplikation som heter `FunRoulette`. Det är ett partyspel där två eller fler deltagare kan vara med och välja mellan fyra kategorier: Enkla, Roliga, Sociala och Kreativa.

Applikationen innehåller totalt 50 utmaningar som är fördelade mellan de fyra kategorierna. När deltagarna väljer en kategori väljer systemet slumpmässigt en utmaning som presenteras i spelet.

Målet med projektet är att utveckla en fungerande webbapplikation och samtidigt tillämpa kunskaper inom CI/CD och DevOps. Det innebär att jag inte bara fokuserar på spelets funktionalitet, utan även på automatiserad testning, kodkvalitet, versionshantering och leverans med hjälp av Docker och Github Actions.

## Utvecklingsmiljö och versionshantering

### Utvecklingsmiljö och tekniker

Projektet utvecklades med `Python 3.12` och `Flask` som ramverk för webbapplikationen. För användargränssnittet användes `HTML`, `CSS` och `JavaScript`. Arbetet genomfördes lokal i Visual Studio Code, där en virtuell Python-miljö (`.venv`) användes för att hantera projektets beroenden separat från övriga Python-installationer på datorn.

Python valdes eftersom det är ett lättläst programmeringsspråk med ett stort utbud av bibliotek och verktyg. Det passar bra för att utveckla projektets spellogik och hantera data från utmaningsbiblioteket.
Ett alternativ hade varit Java, men det hade inneburit en mer omfattande struktur än vad som behövs för detta projekt.

Flask valdes eftersom det är ett lättviktigt webbramverk som passar mindre webbapplikationer som `Funroulette`. Det gör det möjligt att skapa API-rutter och hantera kommunikationen mellan applikationens backend och frontend utan att behöva använda ett mer omfattande ramverk. Ett alternativ hade varit Django, som innehåller fler inbyggda funktioner, men dessa behövs inte i detta fall.

För användargränssnittet användes HTML, CSS och JavaScript. HTML används för att skapa sidans struktur, CSS för utseendet och JavaScript för interaktionen mellan användaren och spelet. Genom att separera dessa delar blir det enklare att utveckla och underhålla applikationen.
HTML-filen `index.html` placerades i mappen `templates`, medan CSS- och JavaScript-filerna placerades i mappen `static`. Detta följer Flasks standardstruktur, vilket gör det enkelt för Flask att hitta HTML-mallarna och hantera de statiska filerna.

### Git och GitHub

Git användes för versionshantering under utvecklingen. Det gör det möjligt att spara ändringar genom commits och följa hur projektets kod utvecklas över tid. Genom versionshistoriken går det även att identifiera när ett problem uppstod och vid behov återgå till en tidigare version.

Github användes för att lagra projektets kod på distans och göra det möjligt att arbeta med Github Actions för att bekräfta att alla tester passeras.

### Branch-struktur och Pull Requests

Arbetet organiserades med separata Git-branches. `main` användes som huvudbranch för den stabila versionen, medan `devops` användes för utveckling och införande av projektets funktioner och CI/CD-konfiguration.

När ändringarna var färdiga skapades en Pull Request från branchen `devops` till `main`. På så sätt kunde ändringarna granskas och CI-kontrollerna köras innan de integrerades i huvudbranchen.

Jag valde att separera CI och CD genom att använda olika triggers för respektive pipeline. CI körs vid push till utvecklingsbranchen och vid Pull Requests mot main. Syftet är att upptäcka fel genom automatiserade tester och kodkvalitetskontroller innan ändringarna integreras i huvudbranchen.

CD startar däremot först när en ändring har integrerats i `main`, vilket sker genom en push till huvudbranchen efter en merge. Då byggs Docker-imagen och publiceras till Github Container Registry (GHCR).

Anledningen till denna uppdelning är att undvika att publicera en ny Docker-image innan ändringarna har kontrollerats. Genom att låta CI kontrollera koden före merge och CD starta efter merge får projektet ett tydligare och mer kontrollerat arbetsflöde. Det minskar risken för att felaktig kod publiceras.

En separat `demo/ci-failure`, användes för att genomföra ett kontrollerat testfel. Detta gjorde det möjligt att demonstrera hur CI-pipelinen upptäcker ett misslyckat test utan att påverka den stabila versionen.

### Beroenden och projektkonfiguration

Projektets Python-beroenden samlades i filen requirements.txt, där Flask, pytest och Ruff anges. Detta gör det möjligt att installera samma beroenden i både den lokala utvecklingsmiljön och CI-miljön på Github Actions.

Filen `.gitignore` används för att utesluta filer och mappar som inte behöver versionshanteras, exempelvis den virtuella miljön (.venv/), cachefiler och tillfälliga testfiler. Det håller GitHub-repot organiserat och förhindrar att onödiga lokala filer skickas till versionshanteringen.

## Utmaningsdata och datamodell

Spelets utmaningar lagras i filen `app/challenges.json`, där totalt 50 utmaningar är organiserade i fyra kategorier: Enkla, Roliga, Sociala och Kreativa.

Jag valde JSON som lagringsformat eftersom det är enkelt att läsa och strukturera data. Ett alternativ hade varit att skriva utmaningarna direkt i Python-koden, men då skulle det bli svårare att uppdatera innehållet utan att ändra i själva programkoden.

Utmaningarna är uppdelade i fyra kategorier för att ge spelarna möjlighet att själva välja vilken typ av utmaning de vill få. När en kategori väljs hämtar systemet tillhörande utmaningar och väljer sedan en av dem slumpmässigt.

Jag valde slumpmässigt urval för att göra spelet mer varierat och oförutsägbart. Ett alternativ hade varit att visa utmaningarna i en bestämd ordning, men då spelupplevelse bli mindre spännande.

Jag har även valt att separera utmaningarnas innehåll från spelets funktioner. JSON-filen innehåller själva utmaningarna, medan `game.py` ansvarar för spellogiken, exempelvis att hämta rätt kategori och välja en slumpmässig utmaning.

Denna uppdelning gör koden mer organiserad och lättare att underhålla. Om jag vill ändra eller lägga till utmaningar kan jag göra det direkt i JSON-filen utan att behöva ändra spellogiken. Det gör också projektet enklare att vidareutveckla i framtiden.

## Applikationens implementation

### Backend och spellogik

Backend utvecklades med `Python` och `Flask`. `Flask` hanterar inkommande förfrågningar från användaren och kopplar samman webbgränsnittet med spelets funktioner. I filen `main.py` definieras applikationens API-rutter, medan `game.py` innehåller funktionerna som hanterar spelets logik.

Denna uppdelning valdes för att skilja webbapplikationens kommunikation från själva spelreglerna. Det gör koden enklare att förstå, testa och underhålla.

### Frontend och användargränssnitt

Frontend-delen utvecklades med HTML, CSS och JavaScript. HTML används för att bygga upp sidans innehåll, CSS ansvarar för design och layout, och JavaScript hanterar interaktionen med användaren.

### Kommunikation mellan frontend och backend

Frontend och backend kommunicerar genom HTTP-förfrågningar till Flask-applikationens API-rutter. När användaren exempelvis väljer en kategori skickar JavaScript en förfrågan till backend. Flask tar emot förfrågan, anropar rätt funktion i spellogiken och returnerar resultatet till frontend.

JavaScript använder sedan svaret för att uppdatera innehållet på webbsidan utan att hela sidan behöver laddas om. Detta gör användningen av spelet smidigare och mer interaktiv.

## Testning och kvalitetssäkring

### Automatiserade tester med pytest

För att kontrollera att applikationens funktioner fungerar som förväntat använde jag `pytest`. Testerna finns i mappen `tests` och är uppdelade i två filer: `test_game.py` och `test_api.py`.

I `test_game.py` testas funktionerna i spellogiken, exempelvis hantering av spelare, kategorier och slumpmässigt urval av utmaningar. I `test_api.py` testas applikationens API-rutter för att kontrollera att de tar emot förfrågningar och returnerar rätt svar.

### Kodkvalitet med Ruff

Utöver funktionstester använde jag Ruff för att kontrollera kodkvaliteten. Ruff analyserar Python-koden och hjälper till att upptäcka exempelvis kodstilproblem och vissa vanliga programmeringsfel.

Jag använde Ruff för att identifiera och åtgärda flera problem i koden: `TRY004`, `PERF102` och `I001`.

- TRY004 – Felaktig typ av undantag: Ruff upptäckte att `ValueError` användes när ett argument hade fel datatyp. I sådana fall är `TypeError` mer lämpligt.
 I `game.py` användes `ValueError` när funktionen kontrollerade om players var en lista. Eftersom problemet gäller fel datatyp ändrade jag undantaget till `TypeError`.

- PERF102 – Ineffektiv iteration över dictionary: I `game.py` användes `challenges.items()` för att gå igenom utmaningarna. Eftersom koden endast behövde värdena, inte kategoriernas namn, kunde jag använda `challenges.values()` istället.

- I001 – Felaktig importordning: Ruff upptäckte att importerna i `main.py` inte följde rekommenderad ordning. Jag ändrade därför ordningen på importerade funktioner från Flask så att de sorterades alfabetiskt.

### Testresultat och kontrollerat testfel

Under utvecklingen kördes testerna både lokalt och genom GitHub Actions. För att verifiera att CI-pipeline fungerade som förväntat genomförde jag ett kontrollerat testfel i en separat Git-branch (demo/ci-failure).

Jag ändrade det förväntade resultatet i testfunktionen `test_validate_players_returns_clean_names` , från `Anna` till `Lisa`, utan att ändra applikationens kod.

När ändringen skickades till Github upptäckte Github Actions felet. Av total 24 tester passerade 23, medan ett test misslyckades med ett `AssertionError` eftersom det faktiska resultatet inte stämmer med testets förväntade resultat. CI-pipelinen markerades därför som misslyckad.

Vid felsökning kunde jag konstatera att applikationen fungerade korrekt, men att testets förväntade resultat var felaktigt. Jag återställde därför det korrekta värdet `Anna` och skickade rättningen till samma branch.

Efter rättningen kördes CI-pipelinen automatiskt igen. Den här gången passerade samtliga 24 tester och pipeline blev grön.

Syftet med det kontrollerade testfelet var inte att testa om själva spelet fungerade, utan att verifiera att CI-pipelinen kunde upptäcka ett fel och rapportera det. Genom att ändra testets förväntade resultat kunde jag kontrollera detta utan att påverka applikationens funktionalitet.

Demonstrationen visade värdet av automatiserad testning och tidig felupptäckt. Den gör det möjligt att identifiera och rätta problem innan ändringar integreras i huvudbranchen.

## CI/CD och leverans

### Continuous Integration

**Vad startar pipelinen?**

  En händelse (event) som startar en workflow i Github Actions. Händelsen bestäms av inställningarna under `on:` i filen `ci.yml`.

**Vilka steg genomförs?**

- Checkout repository – hämtar koden från GitHub.
- Set up Python – installerar och konfigurerar Python 3.12.
- Install dependencies – installerar projektets beroenden från requirements.txt.
- Run tests – kör automatiserade tester med Pytest.
- Run Ruff – kontrollerar kodkvaliteten med Ruff.

För CI-pipelinen valde jag att använda Github Actions med `ubuntu-latest` som körmiljö eftersom det är ett Linux-baserat operativsystem som fungerar bra för Python-projekt och Docker. Ett alternativ hade varit Windows eller macOS, men dessa miljöer behövdes inte för projektets tester och hade inte gett någon tydlig fördel.

Jag använde även version 6 av `actions/checkout` och `actions/setup-python.`. Dessa actions används för att hämta projektets kod och konfigurera Python 3.12 i CI-miljön. Nyare versionerna valts för att använda uppdaterade och underhållna Github Actions i stället för äldre versioner.

### Continuous Delivery

**Vad startar pipelinen?**

En push till branchen `main` startar CD-workflowen automatiskt. Detta anges under `on:` i filen `cd.yml`. Det innebär att när ändringar skickas till huvudbranchen startar processen för att bygga och publicera en ny Docker-image.

**Vilka steg genomförs?**

- `Checkout repository`: Hämtar projektets kod från Github så att den kan användas i byggprocessen.
- `Log in to GitHub Container Registry`: Loggar in på GHCR med hjälp av Github Actions och GITHUB_TOKEN för att få behörighet att publicera Docker-imagen.
- `Build and push Docker image`: bygger en Docker-image utifrån projektets Dockerfile och publicerar den till GitHub Container Registry med taggen latest.

I CD-pipelinen har jag även angett särskilda behörigheter under `permissions`. Behörigheten `read` ger arbetsflödet rätt att läsa projektets kod medan `write` ger tillstånd att publicera Docker-imagen till GHCR. Dessa behörigheter behövs för att arbetsflödet ska kunna genomföra publiceringen.

Jag valde Github Container Registry (GHCR) för att lagra Docker-imagen eftersom det är integrerat med Github och gör det enkelt att koppla den publicerade imagen till projektets repository.

Jag använde också `docker/login-action@v4` och `docker/build-push-action@v7` eftersom tidigare versioner gav en varning om att `Node.js 20` skulle fasa ut i Github Actions. Genom att uppdatera till nyare åtgärdes kompatibilitetsproblemet och CD-pipelinen kunde köras utan denna varning.
Även om varningen inte betyder att pipelinen har misslyckats, hade det kunnat leda till att CD-pipelinen misslyckades med att bygga eller publicera Docker-imagen, eftersom Github planerar att ta bort stödet för `Node.js 20` i framtiden. Vi riskerar då att denna version slutar fungera.

### Sammanhängande arbetsflöde

Projektets arbetsflödet börjar med att ändringar görs i en separat Git-branch `devops`. När ändringarna skickas till Github körs CI-pipelinen automatiskt. Den installerar beroendena, kör testerna med `pytest` och kontrollerar kodkvaliteten med `Ruff`.

När ändringarna är färdiga skapas en Pull Request till `main`. Efter att ändringar har integrerats i `main` startar CD-pipelinen. Den bygger en Docker-image och publicerar den till Github Container Registry (GHCR).

### Docker och containerisering

För att paketera applikationen skapade jag en `Dockerfile` som innehåller instruktioner för att använda Python 3.12, installera projektets beroenden, kopiera applikationens filer och starta Flask-applikationen.

Docker valdes eftersom det gör det möjligt att köra applikationen i en isolerad container med de beroenden som projektet behöver. En annan fördel är att Docker gör applikationen mer portabel, vilket innebär att den kan köras på olika maskiner och operativsystem så länge Docker är installerat och miljön stöder containerns arkitektur, exempelvis AMD64 eller ARM64.

Docker-imagen kan hämtas och köras som en container. I mitt projekt verifierade jag detta genom att bygga imagen både lokalt och via GitHub Actions. Därefter startade jag en container lokalt och kontrollerade via webbläsaren att applikationen fungerade.

## Resultat, begränsningar och lärdomar

### Projektets resultat

Projektet resulterade i en fungerande applikation, FunRoulette. Samtliga 24 automatiserade tester och kodkvalitetskontroller passerade efter rättningarna. Docker-imagen byggdes och publicerades till GHCR, och applikationen verifierades även genom att starta en container lokalt.

### Begränsningar

En begränsning i projektet är att CD-pipelinen endast bygger och publicerar Docker-imagen till GHCR. Den genomför ingen automatisk driftsättning till en extern server.

En framtida förbättring skulle därför vara att koppla pipelinen till en server eller molntjänst där applikationen kan driftsättas automatiskt.

En annan möjlig förbättring är att utöka testningen med fler testfall och att utveckla spelet med fler utmaningar för att användaren får en bättre upplevelse. Det skulle göra applikationen mer omfattande och ge möjlighet att testa fler delar av systemet.

## Lärdomar

Under projektet har jag lärt mig att skapa en CI/CD-process och hur de olika delarna hänger ihop, från utveckling och versionshantering till automatiserad testning och publicering av en Docker-image.

Jag har även lärt mig att implementera automatiserade tester med `pytest` och kontrollera kodkvaliteten med `Ruff`. Det har gett mig en bättre förståelse för hur fel och buggar kan upptäckas tidigt i utvecklingsprocessen genom principen `Shift Left`, vilket kan spara både tid och resurser i framtiden.

En annan viktig lärdom var att arbeta med Git-branches och Pull Requests samt att konfigurera Github Actions för att automatisera projektet.

Sammantaget har projektet gett mig en bättre förståelse för hur DevOps-principer kan användas i ett verkligt utvecklingsprojekt och hur automatisering kan bidra till en mer strukturerad och tillförlitlig utvecklingsprocess.
