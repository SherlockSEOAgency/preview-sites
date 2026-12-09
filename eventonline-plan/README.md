# EventOnline plan: bron van waarheid

`index.html` is de enige bron van het plan en de stand van zaken (basis: de artifact van Emile; laatste update 8/12/2026: volledige Search Console-analyse november, controles live site 6–8/12, aangescherpte taken (EO-08 en B5 stap 1 naar P1), 10 NL-startpagina's leveranciers en stand van het plan op 8/12).
Preview: https://eventonline-plan.preview.sherlockseo.com (statisch, noindex).

## Werkwijze
- Wijzigen = PR op deze map, of een werkitem in Sherlock (MCP) dat naar deze map verwijst. Niet meer bewerken in losse artifacts of PDF's.
- Elke agent (Claude Code, Sherlock/BOSS) en elke mens werkt hier. Eén PR per wijziging, met bron en datum bij elk cijfer.
- De pagina is tweetalig: elke tekst heeft een NL-attribuut (`data-nl`) en een EN-tekst, of `nl:`/`en:` in het script. Pas beide aan.
- Statusgegevens (onderdelen, stappen) staan in het script onder `ITEMS` en `STEPS`.
- `apply_19nov_updates.py` is eenmalig (de update van 19/11) en hoeft niet opnieuw te draaien.

## Uitrol
Coolify-app `eventonline-plan-preview` bouwt deze map (nginx, zie `Dockerfile`). Zet automatisch uitrollen aan op `main`, anders moet iemand de deploy starten.
