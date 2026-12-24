# Het slot

Twee plekken: het laatste bericht in de chat en de laatste bladzijde van het album. Gebruik de teksten letterlijk. Goedgekeurd door Ilona op 23 december 2026.

## In de chat, direct na de afsluiting

> Nog één ding, en dan laat ik je echt met rust. (Bijna.)
>
> Die zak M&M's van het begin? Die is voor bij het bouwen. Ik ben deze kerstvakantie namelijk bezig met een kneiter van een update van mijn cursus. Hij gaat Claude voor Fotografen 2.0 heten en in januari is hij af. 🤓
>
> Wat je net deed, was Claude iets laten máken in plaats van een tekstje laten schrijven. Daar gaat 2.0 helemaal over. Je krijgt collega's. Met een naam en een taak. Denk aan:
>
> 📬 eentje die het antwoord op een aanvraag al klaarzet terwijl jij nog op een bruiloft staat
> ✍️ eentje die de blog over die shoot schrijft, in jouw woorden
> 📖 eentje die je brochure opmaakt
> 🗓️ en eentje die bijhoudt wat er blijft liggen. (Ja. Ook [wat er bij haar het hele jaar bleef liggen].)
>
> Jij blijft de baas. Zij doen het werk waar jij 's avonds om half tien geen zin meer in hebt.
>
> En het mooie: zo heb je Claude helemaal ingericht voordat je nieuwe seizoen begint. Dus niet in mei, tussen twee bruiloften door.
>
> Sta je op de wachtlijst, dan hoor jij als eerste dat we opengaan.
>
> 👉 [Zet me op de wachtlijst](https://www.deonlineproductfabriek.nl/claude-2-0)

Zet de vier regels met een emoji elk op een eigen regel. Bij de laatste vul je tussen de haakjes in wat er bij haar het hele jaar bleef liggen, in haar eigen woorden en kort (bijvoorbeeld: "Ja. Ook die vijf albums."). Noemde ze niets dat bleef liggen, laat die zin tussen haakjes dan weg.

Zet de link altijd als klikbare tekst, nooit als los adres. Zeg er verder niets over en vraag er niet op door. Beloof niets over de cursus dat hier niet staat: geen prijs, geen datum anders dan januari, geen andere onderdelen.

## In het album: het blok `slot` in de gegevens

Neem dit blok letterlijk over in `gegevens.json`:

```json
"slot": {
  "label": "En nu?",
  "kop": "Dit was je jaar. Nu de rest nog.",
  "alineas": [
    "In januari komt Claude voor Fotografen 2.0, een kneiter van een update van mijn cursus. Je krijgt collega's. Denk aan eentje die je aanvragen klaarzet, eentje die je blogs schrijft en eentje die je brochure opmaakt. Zo heb je Claude helemaal ingericht voordat je nieuwe seizoen begint.",
    "Sta je op de wachtlijst, dan hoor jij als eerste dat we opengaan."
  ],
  "knop": "Zet me op de wachtlijst",
  "link": "https://www.deonlineproductfabriek.nl/claude-2-0"
}
```
