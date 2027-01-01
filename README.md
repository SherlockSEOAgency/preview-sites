# Preview Sites

Static HTML previews for Sherlock client presentations.

## Regels (bindend voor elke preview)

1. **Previews versturen NIETS.** Geen `mailto:`, geen formulier-POST, geen
   externe endpoints. Elke CTA-knop en elk formulier blijft zichtbaar (het gaat
   om het ontwerp) maar is inert: klik toont alleen een label
   "voorbeeld — nog niet actief". Zie `tilborghs-preview/` voor het
   `data-inert`-patroon (CSS + 6-regel script).
2. **Zelfstandig bestand.** Fonts en afbeeldingen als data-URI; geen externe hosts.
3. **Alleen echt klantmateriaal.** Foto's van de eigen site van de klant, nooit
   stock of gegenereerd beeld; scores/reviews als invul-placeholder, nooit verzonnen.
4. **noindex.** De nginx-Dockerfile zet `X-Robots-Tag: noindex, nofollow` — overnemen.

## Sites
- `eventonline-deck/` -> eventonline-deck.preview.sherlockseo.com
- `eventonline/` -> eventonline.preview.sherlockseo.com
- `eventonline-plan/` -> eventonline-plan.preview.sherlockseo.com (plan en stand van zaken 6/12/2026, statisch, noindex)

- `asbitech-final/` -> asbitech-final.preview.sherlockseo.com (multi-page NL+FR, same-origin assets; formulieren inert) — doorverwezen (301) naar asbitech-watson.preview.sherlockseo.com sinds 14/10/2026; bronbestanden blijven
- `story-gesprek/`, `story-deductie/`, `story-babbelen/` -> `story-<name>.preview.sherlockseo.com`: three homepage story directions for sherlockseo.com (built from `_story-shared/` with `node _story-shared/build.mjs`; buttons inert).
- `styleathome-demo/` -> styleathome-demo.preview.sherlockseo.com (Style at Home: .eu-portaal + .be-landensite + /snelheid/; statisch, noindex, geen trackers; echte teksten/beelden van styleathome.be/.eu/.es per 5/11/2026)
- `ck-design-variants/` -> ck-design.preview.sherlockseo.com (index) + ck-design-{a,b,c,d}.preview.sherlockseo.com: CK Service home + dienstpagina in vier ontwerprichtingen (Sherlock-presets craft/professional/warm/modern; engine direction.css verbatim; één Coolify-app met vijf hostnamen, `build.py` genereert vanuit `design_direction.py`; knoppen inert, noindex)
- `sherlockseo-bewijs/` -> sherlockseo-bewijs.preview.sherlockseo.com (concept volledige site 'Eerst het bewijs', 23/11/2026; build in mcp-audit-platform .sherlock-site/build.py; formulieren inert, noindex)

## Uitrollen

`main` is wat live staat. Het script `preview-sync` op de Hermes-box vergelijkt elke 10 minuten
de live pagina van elke map met `origin/main` en rolt zelf uit wat afwijkt (één build tegelijk).
Een merge naar `main` is dus binnen ongeveer 10 minuten live: geen werkitem, geen grant en geen
handmatige Coolify-deploy nodig. Een nieuwe map heeft wel eerst een Coolify-app nodig.
- `sherlockseo-need-preview/` -> sherlockseo-need.preview.sherlockseo.com (sherlockseo.com uit de beslissingen per zoekvraag, staging-run 22/12/2026; Engelse homepage gecomponeerd per behoefte; gegenereerd door de statische preview-keten, noindex)
- `a4w-voorstel-7k4d/` -> a4w-voorstel-7k4d.preview.sherlockseo.com (ontwerp homepage en modelpagina A4W, 23/12/2026; formulieren inert, noindex)
- `boxinoffice-onepager/` -> boxinoffice-onepager.preview.sherlockseo.com (Box in Office, kantoormerk van Style at Home: ontwerp onepager 24/12/2026 voor feedback; foto's en huisstijl van styleathome.be; alleen mailto/tel naar de klant zelf, geen formulier, noindex)
- `sah-lu/`, `sah-rs/`, `sah-me/` -> sah-<land>.preview.sherlockseo.com (Style at Home: partner-onepager per landdomein .lu (FR/DE/EN), .rs (SR/EN), .me (CG/EN); gegenereerd door `_sah-landen/build.py`; alleen mailto/tel naar de klant zelf, geen formulier, noindex; vertalingen niet door een moedertaalspreker nagelezen)
- `sherlock-campagne/` -> sherlock-campagne.preview.sherlockseo.com en `sherlock-campagne-ads/` -> sherlock-campagne-ads.preview.sherlockseo.com: Sherlocks eigen campagnepagina's (breed en Google Ads), op vraag van Jef 29/12/2026 online gezet om te delen; statisch, noindex, klantnamen die nog nagevraagd worden zijn weggelaten. **Tijdelijke uitzondering op regel 1:** de aanvraagknop is een gewone link naar `https://www.sherlockseo.com/nl/contact/` (er wordt niets vanaf de preview verstuurd). Vervalt zodra deze pagina's op sherlockseo.com zelf staan met het gemeten aanvraagformulier; dan gaan deze mappen weg.
