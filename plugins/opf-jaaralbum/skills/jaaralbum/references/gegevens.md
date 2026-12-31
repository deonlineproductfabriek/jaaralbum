# De gegevens van het album

Het album leest één JSON-bestand. Alle waarden zijn gewone tekst, ook getallen en bedragen.

Zo schrijf je de teksten:

- **In de ik-vorm, in haar stem.** Gebruik haar woorden, haar anekdotes, haar namen en haar details uit haar aantekeningen.
- **Vertel, plak niet.** Een seizoen is een klein verhaal met een begin en een kantelpunt, geen rij van haar zinnen in een andere volgorde. Werk en thuis door elkaar, zoals zij het vertelde.
- **Kort.** Een album heeft weinig tekst. Houd je aan de lengtes hieronder.
- **Verzin niets.** Geen aantallen, namen of gebeurtenissen die niet in haar aantekeningen staan. Wat ontbreekt, laat je weg.
- **Geen grappen van Ilona** in het album, alleen grappen die zij zelf maakte.
- **Geen lange gedachtestreepjes.** Het script weigert ze.

```json
{
  "versie": 2,
  "jaar": "2026",
  "volgendJaar": "2027",
  "naam": "de naam voor op de kaft, zoals zij koos",
  "zin": "haar jaar in één zin, in haar woorden, hooguit twaalf woorden",
  "getallen": [["20", "bruiloften"], ["62", "gezinnen voor mijn lens"], ["3", "vrije weekenden"], ["4", "foto's waar ik zelf op sta"]],
  "fotoVanHetJaar": {"bijschrift": "wat erop staat, hooguit acht woorden", "tekst": "drie tot vijf zinnen: waarom dit de foto van het jaar is", "liggend": false},
  "nieuw": {"bijschrift": "wat erop staat", "tekst": "twee tot vier zinnen: wat ze nu kan en vorig jaar nog niet"},
  "seizoenen": [
    {
      "naam": "Winter",
      "titel": "een titel van hooguit vijf woorden",
      "maanden": "Januari, februari en maart",
      "alineas": ["twee of drie korte alinea's, samen hooguit 90 woorden"],
      "quote": "één zin die zij letterlijk zei en die blijft hangen",
      "fotoWerk": "bijschrift bij de foto van haar werk",
      "fotoThuis": "bijschrift bij de foto van thuis",
      "plus": ["wat energie gaf, hooguit drie"],
      "min": ["wat energie kostte, hooguit drie"]
    }
  ],
  "patronen": [{"titel": "het patroon in één zin, in de ik-vorm", "bewijs": "waar je dat aan ziet, een of twee zinnen"}],
  "klanten": "twee of drie zinnen over de klanten die ze nog tien keer wil",
  "klantFoto": "bijschrift bij de foto van haar fijnste klant",
  "vakerFoto": "bijschrift bij de foto van het werk dat ze vaker wil maken",
  "uren": [{"soort": "Gezinsshoot", "aantal": "38", "uren": "7,5", "prijs": "€ 295", "perUur": "€ 39"}],
  "urenNoot": "Uren zijn mijn eigen schatting, van het eerste mailtje tot de galerij. Bedragen zijn afgerond en zonder btw. Mijn kosten zijn er nog niet af.",
  "stapels": {"houden": ["..."], "bijwerken": ["..."], "weg": ["..."]},
  "plan": {
    "doel": "haar ene doel in één zin",
    "vast": ["wat er al vaststaat"],
    "grenzen": ["haar grenzen"],
    "seizoenen": {"winter": "...", "voorjaar": "...", "zomer": "...", "najaar": "..."},
    "stap": "haar eerste stap, deze week",
    "dinsdag": "haar gewone dinsdag, vier tot zes zinnen in de tegenwoordige tijd",
    "twijfel": "waar ze zelf nog aan twijfelt, en wat ze daarmee doet"
  },
  "voorkantVolgendJaar": {"zin": "de zin die volgend jaar op de voorkant moet staan", "bijschrift": "Deze hangt naast die van [jaar]."},
  "slot": {},
  "fotoBestanden": {"jaar": "/pad/naar/haar/foto.jpg"}
}
```

Regels:

- Precies vier seizoenen, met de namen Winter, Voorjaar, Zomer, Najaar, in die volgorde. De maanden mag je schuiven.
- Ging er in een seizoen iets zwaars voorbij en houdt ze het klein, vul dan alleen in wat ze wilde. `quote` mag dan `""` zijn en `plus` en `min` mogen `[]` zijn: die plekken blijven gewoon wit.
- Vier getallen op de titelpagina, die samen haar jaar vertellen. Niet alleen omzet.
- Bedragen in `uren` zijn afgerond op hele euro's. `perUur` is de omzet per uur zonder btw. Pas `urenNoot` aan op wat je rekende: met of zonder btw, en of haar kosten eraf zijn. Gaf ze haar kosten, noem dan in `urenNoot` in één zin welk deel er na kosten ongeveer overblijft.
- `uren` mag leeg zijn (`[]`) als ze geen uren gaf. `nieuw` mag weg als ze die vraag oversloeg.
- Maak je het album vóór stap 5, laat `plan` en `voorkantVolgendJaar` dan weg. Na stap 5 maak je het album opnieuw, met die twee erin.
- `slot` neem je letterlijk over uit `slot.md`.
- `fotoVanHetJaar.liggend`: `true` als haar foto van het jaar liggend is. Die komt dan over twee bladzijden. Geeft ze de foto mee, dan bepaalt het script dit zelf.
- `fotoBestanden` gebruik je alleen als ze haar foto's in de chat heeft gesleept. De vakken heten: `jaar`, `nieuw`, `klant` (haar fijnste klant), `vaker` (het werk dat ze vaker wil maken), `winter-werk`, `winter-thuis`, `voorjaar-werk`, `voorjaar-thuis`, `zomer-werk`, `zomer-thuis`, `najaar-werk`, `najaar-thuis`. Per vak het pad naar het geüploade bestand. Een vak zonder foto laat je weg: dat blijft grijs en klikt ze zelf vol.
