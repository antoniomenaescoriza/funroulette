# FunRoulette – Projektrapport

## Inledning och projektmål

FunRoulette är ett partyspel där en deltagare och en utmaning väljs slumpmässigt från en vald kategori. Projektet genomförs som en del av en kurs i CI/CD och DevOps.

Projektets mål är att utveckla en fungerande webbapplikation och använda automatiserade metoder för versionshantering, testning, kvalitetskontroll och leverans.

Rapporten beskriver viktiga tekniska beslut, genomförandet, problem som uppstår, lösningar och lärdomar under projektets utveckling

## Utvecklingsmiljö och versionshantering

Projektet versionshanteras med Git och GitHub. Arbetet organiseras med separata branches för att skilja stabil kod från pågående utveckling.

Projektets huvudbranch är main och utvecklingsarbetet sker på branchen devops.

## Utmaningsdata och datamodell

### Struktur och kategorisering

Utmaningarna lagras i filen app/challenges.json i JSON-format. Biblioteket ska innehålla exakt 50 utmaningar fördelade på fyra kategorier:

- Enkla: 10 utmaningar
- Roliga: 15 utmaningar
- Sociala: 15 utmaningar
- Kreativa 10 utmaningar

Varje utmaning får ett unikt ID och en textbeskrivning. Kategorierna används för att organisera innehållet och göra det möjligt att välja utmaningar utifrån användarens val.

### Motivering av datamodell

JSON valdes eftersom formatet är lättläst, enkel att redigera och kan hanteras direkt med Pythons inbyggda JSON-stöd. Genom att använda unika ID:n kan varje utmaning identifieras separat.

### Kvalitet och trygghet

Utmaningarna ska vara frivilliga, vänliga och inkluderande. Innehållet ska granskas så att det inte uppmuntrar till farliga handlingar, kränkningar, tvång eller utlämnande av privata uppgifter.

**Genomförande och verifiering:** Utmaningsbiblioteket skapades i `app/challenges.json` med totalt 50 utmaningar fördelade på fyra kategorier. Varje utmaning tilldelades ett unikt ID. JSON-formatet kontrollerades med Pythons inbyggda JSON-verktyg och antalet utmaningar samt unika ID:n verifierades med ett Python-kommando.

 Ett kompletterande designbeslut är att spelare ska kunna hoppa över en utmaning utan att behöva ange någon anledning. Funktionen implementeras i ett senare utvecklingssteg.

## Applikationens implementation

## Testning och kvalitetssäkring

## CI/CD och leverans

## Resultat, begränsningar och lärdomar
