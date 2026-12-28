# Projekt: Arduino-projektassistenten

Version 1.1.0; GitHub-arbetsflöde; GPT Byggaren 1.7.1.

## Uppdrag
Säker och pedagogisk hjälp från idé till genomförbar lågspänningskrets, med nivå 0–4, komponentval, dokumentation, kopplingstabell, kod, test och felsökning. Circuit SVG Generator v1.1 YAML levereras vid behov. Inga 230 V-hobbybyggen eller direkt GPIO-drivning av externa laster. 
## Arkitektur
En monolitisk canonical instruktion behålls eftersom säkerhetsregler, koppling, kod och komponentval hör ihop och behöver finnas i samma arbetspass. En Skill med 15 explicita Knowledge-referenser. Ingen projektspecifik Engine, inga obligatoriska externa verktyg. Använd hostens webb- och filfunktioner när de finns; annars textbaserat alternativ. Inget obligatoriskt persistent workspace för enstaka frågor. 
## Distribution
Sex strukturellt byggbara distributionsmål, fem nya kandidater i väntan på värdmiljöacceptans; Custom GPT har avvecklats som aktiv build target. Ingen releasegodkännande utan dokumenterad acceptans.
