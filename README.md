# Oefentoets Nederlands

Oefen de begrippen en het verhaal **Kijk niet achterom** (Luna).

- **Webpagina:** https://doomawl2.github.io/nederlandsoefentoes/ (na het aanzetten van GitHub Pages, zie hieronder)
- **Exe (Windows):** zie de pagina *Releases* of het tabblad *Actions* (artifact `Oefentoets-exe`).

## Wat zit erin

- Waar/niet waar, meerkeuze en open vragen (alles of per soort).
- Open antwoorden worden lokaal nagekeken: het programma kijkt of je antwoord **lijkt** op het juiste antwoord.
- Bij twijfel vergelijk je zelf met het juiste antwoord en kies je "klopt" of "klopt niet".
- Het verhaal in een zijbalk (📖), pagina voor pagina met pijlen.
- Geluid met sliders, sneltoetsen (1–4, Enter, M) en beste scores.
- Geen sleutel, geen account, geen verbinding met internet nodig na het openen.

## Bouwen

- **Webpagina:** bewerk `tools/app.html`, draai `python tools/build_data.py` en `python tools/build_web.py`, en kopieer `index.html` naar de root.
- **Exe lokaal:** installeer Python, ga naar `exe/` en dubbelklik op `build.bat`.
- **Exe via GitHub:** elke wijziging aan `index.html` of `exe/` bouwt automatisch een exe op een Windows-machine (zie *Actions*). Bij een tag `v1.0` komt de exe ook op de *Releases*-pagina.

## GitHub Pages aanzetten

Settings → Pages → Source: *Deploy from a branch*, branch `main`, map `/ (root)`, Save.

## Bronnen

- `tools/vragen.txt`: de vragen (deel 1, 2 en 3).
- `tools/pagina_bron/`: de tekst van het verhaal, pagina 1 t/m 10. Overal waar "Ralph" stond, staat "Ralf".
