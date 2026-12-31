#!/usr/bin/env python3
"""Zet de gegevens (en als ze er zijn de foto's) van een fotograaf in het vaste Jaaralbum.

Gebruik:  python3 vul.py <gegevens.json> <uitvoer.html>

Foto's meegeven: zet in gegevens.json een blok "fotoBestanden" met per vak het pad
naar het bestand, bijvoorbeeld {"jaar": "/mnt/user-data/uploads/IMG_1.jpg"}.
Vakken: jaar, nieuw, klant, vaker, winter-werk, winter-thuis, voorjaar-werk, voorjaar-thuis,
zomer-werk, zomer-thuis, najaar-werk, najaar-thuis.
Het albumbestand zelf (assets/album-begin.html en album-eind.html, de gegevens komen ertussen)
wordt nooit met de hand aangepast."""
import base64, io, json, os, shutil, subprocess, sys, tempfile

hier = os.path.dirname(os.path.abspath(__file__))
assets = os.path.join(hier, '..', 'assets')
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



def verklein_mac(pad, maat):
    """Zonder Pillow op een Mac: verkleinen met sips, dat op elke Mac staat. Geeft (bytes, liggend) of None."""
    if sys.platform != 'darwin' or not shutil.which('sips'):
        return None
    with tempfile.TemporaryDirectory() as map_:
        uit = os.path.join(map_, 'foto.jpg')
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '78', '-Z', str(maat), pad, '--out', uit],
                       check=True, capture_output=True)
        info = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', '-g', 'orientation', uit],
                              check=True, capture_output=True, text=True).stdout
        w = dict(r.strip().split(': ', 1) for r in info.splitlines() if ': ' in r)
        b, h = int(w['pixelWidth']), int(w['pixelHeight'])
        if w.get('orientation', '1') in ('5', '6', '7', '8'):
            b, h = h, b
        return open(uit, 'rb').read(), b > h * 1.15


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
            elif (klein := verklein_mac(pad, 1500 if vak == 'jaar' else 1100)):
                data, liggend = klein
                if vak == 'jaar':
                    g['fotoVanHetJaar']['liggend'] = liggend
            else:
                data = open(pad, 'rb').read()
                if len(data) > 900_000:
                    meldingen.append(f'Foto voor "{vak}" is te groot om zonder verkleinen mee te nemen; dat vak blijft open.'); continue
            fotos[vak] = 'data:image/jpeg;base64,' + base64.b64encode(data).decode()
        except Exception as fout:
            meldingen.append(f'Foto voor "{vak}" kon niet gelezen worden ({fout}); dat vak blijft open.')
    if fotos:
        g['fotos'] = fotos

begin, eind = (open(os.path.join(assets, d), encoding='utf-8').read() for d in ('album-begin.html', 'album-eind.html'))
blok = json.dumps(g, ensure_ascii=False).replace('</', '<\\/')
nieuw = begin + blok + eind
open(sys.argv[2], 'w', encoding='utf-8').write(nieuw)
print('Klaar:', sys.argv[2], round(len(nieuw.encode('utf-8')) / 1024), 'KB,', len(fotos), "foto's erin,", len(VAKKEN) - len(fotos), 'vakken open')
for m in meldingen:
    print('Let op:', m)
