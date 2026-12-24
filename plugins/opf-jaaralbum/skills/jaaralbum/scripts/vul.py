#!/usr/bin/env python3
"""Zet de gegevens (en als ze er zijn de foto's) van een fotograaf in het vaste Jaaralbum.

Gebruik:  python3 vul.py <gegevens.json> <uitvoer.html>

Foto's meegeven: zet in gegevens.json een blok "fotoBestanden" met per vak het pad
naar het bestand, bijvoorbeeld {"jaar": "/mnt/user-data/uploads/IMG_1.jpg"}.
Vakken: jaar, nieuw, klant, vaker, winter-werk, winter-thuis, voorjaar-werk, voorjaar-thuis,
zomer-werk, zomer-thuis, najaar-werk, najaar-thuis.
Het albumbestand zelf (assets/album-motor.html) wordt nooit met de hand aangepast."""
import base64, io, json, os, re, sys

hier = os.path.dirname(os.path.abspath(__file__))
motor = os.path.join(hier, '..', 'assets', 'album-motor.html')
VAKKEN = ['jaar', 'nieuw', 'klant', 'vaker'] + [s + k for s in ('winter', 'voorjaar', 'zomer', 'najaar') for k in ('-werk', '-thuis')]

g = json.load(open(sys.argv[1], encoding='utf-8'))
verplicht = ['jaar', 'volgendJaar', 'naam', 'zin', 'getallen', 'fotoVanHetJaar', 'seizoenen', 'patronen', 'stapels', 'slot']
mist = [k for k in verplicht if k not in g]
if mist:
    sys.exit('Deze velden ontbreken in de gegevens: ' + ', '.join(mist))
namen = [str(s.get('naam', '')).lower() for s in g['seizoenen']]
if namen != ['winter', 'voorjaar', 'zomer', 'najaar']:
    sys.exit('Er moeten precies vier seizoenen zijn met de namen Winter, Voorjaar, Zomer, Najaar, in die volgorde.')
tekst = json.dumps(g, ensure_ascii=False)
if '\u2014' in tekst or '\u2013' in tekst:
    sys.exit('Er staat een lang gedachtestreepje in de gegevens. Vervang het door een komma of een punt.')

fotos, meldingen = {}, []
bestanden = g.pop('fotoBestanden', None) or {}
if bestanden:
    try:
        from PIL import Image, ImageOps
    except Exception:
        Image = None
    for vak, pad in bestanden.items():
        if vak not in VAKKEN:
            meldingen.append(f'Onbekend vak "{vak}" overgeslagen.'); continue
        if not pad or not os.path.exists(pad):
            meldingen.append(f'Foto voor "{vak}" niet gevonden: {pad}'); continue
        try:
            if Image:
                im = ImageOps.exif_transpose(Image.open(pad)).convert('RGB')
                if vak == 'jaar':
                    g['fotoVanHetJaar']['liggend'] = im.width > im.height * 1.15
                im.thumbnail((1500, 1500) if vak == 'jaar' else (1100, 1100))
                buf = io.BytesIO(); im.save(buf, 'JPEG', quality=78, optimize=True)
                data = buf.getvalue()
            else:
                data = open(pad, 'rb').read()
                if len(data) > 900_000:
                    meldingen.append(f'Foto voor "{vak}" is te groot om zonder verkleinen mee te nemen; dat vak blijft open.'); continue
            fotos[vak] = 'data:image/jpeg;base64,' + base64.b64encode(data).decode()
        except Exception as fout:
            meldingen.append(f'Foto voor "{vak}" kon niet gelezen worden ({fout}); dat vak blijft open.')
    if fotos:
        g['fotos'] = fotos

html = open(motor, encoding='utf-8').read()
blok = json.dumps(g, ensure_ascii=False).replace('</', '<\\/')
nieuw, n = re.subn(r'(<script type="application/json" id="album-data">).*?(</script>)', lambda m: m.group(1) + blok + m.group(2), html, count=1, flags=re.S)
if n != 1:
    sys.exit('Het gegevensblok is niet gevonden in het albumbestand.')
open(sys.argv[2], 'w', encoding='utf-8').write(nieuw)
print('Klaar:', sys.argv[2], round(len(nieuw.encode('utf-8')) / 1024), 'KB,', len(fotos), "foto's erin,", len(VAKKEN) - len(fotos), 'vakken open')
for m in meldingen:
    print('Let op:', m)
