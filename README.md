# Oefentoets Nederlands

Oefen de begrippen en het verhaal **Kijk niet achterom** (Luna).

- **Webpagina:** https://doomawl2.github.io/nederlandsoefentoes/
- **Exe (Windows):** zie de pagina *Releases* of het tabblad *Actions* (artifact `Oefentoets-exe`).

## Wat zit erin

- Waar/niet waar, meerkeuze en open vragen (alles of per soort).
- Open antwoorden worden lokaal nagekeken: het programma kijkt of je antwoord **lijkt** op het juiste antwoord, zonder vaste lijst met goede antwoorden.
- Optioneel: AI-nakijken met je eigen Anthropic-sleutel. Alleen antwoorden die lokaal niet zeker goed zijn gaan naar de AI. Heb je geen sleutel, dan wordt alles lokaal nagekeken.
- Het verhaal in een zijbalk (📖), pagina voor pagina met pijlen.
- Geluid met sliders, sneltoetsen (1–4, Enter, M) en beste scores.

## Je sleutel

De sleutel wordt alleen in je eigen browser of exe bewaard (localStorage). Hij staat niet in deze repository of op de pagina. Wis hem op een gedeelde computer via *Instellingen → Sleutel wissen*.

## Bouwen

- **Webpagina:** bewerk `tools/app.html`, en draai daarna `python tools/build_data.py` en `python tools/build_web.py`. Daarna is `index.html` bijgewerkt (kopieer die naar de root als je hem lokaal maakt).
- **Exe lokaal:** installeer Python, ga naar `exe/` en dubbelklik op `build.bat`.
- **Exe via GitHub:** elke wijziging aan `index.html` of `exe/` bouwt automatisch een exe op een Windows-machine (zie *Actions*). Bij een tag `v1.0` komt de exe ook op de *Releases*-pagina.

## Bronnen

- `tools/vragen.txt`: de vragen (deel 1, 2 en 3).
- `tools/pagina_bron/`: de tekst van het verhaal, pagina 1 t/m 10. Overal waar "Ralph" stond, staat "Ralf".
