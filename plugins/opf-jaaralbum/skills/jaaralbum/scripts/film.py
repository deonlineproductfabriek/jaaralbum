#!/usr/bin/env python3
"""Maakt het deelfilmpje bij het Jaaralbum: haar foto's vallen een voor een op tafel,
daarna een kaart met haar jaar en haar jaarzin. Staand (1080x1920), ongeveer twaalf seconden, mp4.

Gebruik:  python3 film.py <gegevens.json> <uitvoer.mp4>

Leest uit gegevens.json: jaar, zin, naam en het blok "fotoBestanden" (dezelfde als voor vul.py).
Zonder foto's maakt het script niets en meldt dat. Heeft ffmpeg nodig; staat dat er niet,
dan probeert het script het pakket imageio-ffmpeg."""
import json, os, shutil, subprocess, sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
except ImportError:
    sys.exit("FOUT: Pillow ontbreekt. Draai: pip install pillow")

HIER = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.join(HIER, "..", "assets", "film")
W, H, FPS = 1080, 1920, 25
VOLGORDE = ["winter-werk", "voorjaar-thuis", "zomer-werk", "klant", "najaar-werk", "winter-thuis",
            "vaker", "zomer-thuis", "voorjaar-werk", "nieuw", "najaar-thuis", "jaar"]
# plek van elke kaart: x en y in procenten van het beeld, draaiing in graden
PLEK = [(26, 32, -7), (74, 31, 6), (27, 51, 5), (73, 50, -5), (26, 70, -4), (74, 69, 7),
        (50, 40, -2), (50, 61, 4), (38, 33, 3), (62, 70, -6), (40, 57, 2), (60, 43, 3)]
GEEL = (244, 166, 3)


def ffmpeg_pad():
    p = shutil.which("ffmpeg")
    if p:
        return p
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        pass
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "imageio-ffmpeg"],
                       check=True, capture_output=True, timeout=180)
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def font(naam, maat):
    return ImageFont.truetype(os.path.join(FILM, naam), maat)


def met_schaduw(kaart, hoek):
    """Draait de kaart en legt er een zachte schaduw onder. Geeft een RGBA-plaatje terug."""
    k = kaart.rotate(hoek, resample=Image.BICUBIC, expand=True)
    rand = 46
    doek = Image.new("RGBA", (k.width + 2 * rand, k.height + 2 * rand), (0, 0, 0, 0))
    schaduw = Image.new("RGBA", doek.size, (0, 0, 0, 0))
    schaduw.paste((0, 0, 0, 120), (rand, rand + 14), k.split()[3])
    schaduw = schaduw.filter(ImageFilter.GaussianBlur(16))
    doek = Image.alpha_composite(doek, schaduw)
    doek.alpha_composite(k, (rand, rand))
    return doek


def instax(pad, breed=372):
    """Een foto in een instax-kaart: smalle rand boven en opzij, brede rand onder."""
    zij, boven, onder = round(breed * .074), round(breed * .13), round(breed * .31)
    vb = breed - 2 * zij
    vh = round(vb * 62 / 46)
    foto = ImageOps.exif_transpose(Image.open(pad)).convert("RGB")
    foto = ImageOps.fit(foto, (vb, vh), Image.LANCZOS, centering=(0.5, 0.4))
    kaart = Image.new("RGBA", (breed, boven + vh + onder), (243, 242, 238, 255))
    ImageDraw.Draw(kaart).rectangle((zij - 1, boven - 1, zij + vb, boven + vh), outline=(205, 203, 198, 255))
    kaart.paste(foto, (zij, boven))
    return kaart


def regels(tekst, f, breed, d):
    uit, regel = [], ""
    for woord in tekst.split():
        proef = (regel + " " + woord).strip()
        if d.textlength(proef, font=f) <= breed or not regel:
            regel = proef
        else:
            uit.append(regel)
            regel = woord
    if regel:
        uit.append(regel)
    return uit


def slotkaart(jaar, zin, naam, breed=842):
    marge = round(breed * .07)
    fj, fz, fn = font("Gloock.ttf", 250), font("Gloock.ttf", 54), font("DMMono.ttf", 25)
    proef = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    zr = regels(zin, fz, breed - 2 * marge, proef)[:4]
    hoog = round(breed * .09) + 250 + 30 + len(zr) * 66 + 60 + 30 + round(breed * .09)
    kaart = Image.new("RGBA", (breed, hoog), (251, 250, 247, 255))
    d = ImageDraw.Draw(kaart)
    y = round(breed * .09) - 30
    d.text((breed / 2, y), str(jaar), font=fj, fill=(27, 26, 25), anchor="ma")
    y += 250 + 40
    for r in zr:
        d.text((breed / 2, y), r, font=fz, fill=(27, 26, 25), anchor="ma")
        y += 66
    y += 46
    tekst = " ".join(naam.upper())
    d.text((breed / 2, y), tekst, font=fn, fill=(141, 138, 134), anchor="ma")
    return kaart


def tekstlaag(tekst, f, kleur, hoek=0, breed=W):
    if breed is None:
        breed = int(ImageDraw.Draw(Image.new("RGB", (10, 10))).textlength(tekst, font=f)) + 40
    laag = Image.new("RGBA", (breed, f.size * 2), (0, 0, 0, 0))
    schaduw = Image.new("RGBA", laag.size, (0, 0, 0, 0))
    ImageDraw.Draw(schaduw).text((breed / 2, f.size), tekst, font=f, fill=(0, 0, 0, 170), anchor="mm")
    schaduw = schaduw.filter(ImageFilter.GaussianBlur(7))
    laag = Image.alpha_composite(laag, schaduw)
    ImageDraw.Draw(laag).text((breed / 2, f.size), tekst, font=f, fill=kleur + (255,), anchor="mm")
    return laag.rotate(hoek, resample=Image.BICUBIC, expand=True) if hoek else laag


def doorzichtig(laag, a):
    if a >= 1:
        return laag
    uit = laag.copy()
    uit.putalpha(uit.split()[3].point(lambda v: int(v * a)))
    return uit


def uit_ease(t):
    return 1 - (1 - t) ** 3


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    D = json.load(open(sys.argv[1], encoding="utf-8"))
    fb = D.get("fotoBestanden") or {}
    paden = []
    for vak in VOLGORDE:
        p = fb.get(vak)
        if p and os.path.isfile(p) and p not in paden:
            paden.append(p)
    if not paden:
        sys.exit("GEEN FILM: er staan geen foto's in fotoBestanden. Het filmpje heeft minstens een foto nodig.")
    ff = ffmpeg_pad()
    if not ff:
        sys.exit("GEEN FILM: ffmpeg is hier niet beschikbaar en kon niet worden opgehaald.")

    tafel = Image.open(os.path.join(FILM, "tafel.jpg")).convert("RGBA")
    titel = tekstlaag("Mijn %s in één album" % D.get("jaar", ""), font("Caveat.ttf", 104), (246, 239, 226), hoek=2)
    kaarten = [met_schaduw(instax(p), -PLEK[i][2]) for i, p in enumerate(paden[:len(PLEK)])]
    slot = met_schaduw(slotkaart(D.get("jaar", ""), D.get("zin", ""), D.get("naam", "")), 1.5)
    merk = Image.open(os.path.join(FILM, "merk.png")).convert("RGBA")
    merk = merk.resize((round(merk.width * 74 / merk.height), 74), Image.LANCZOS)
    naam = tekstlaag("@deonlineproductfabriek", font("Caveat.ttf", 60), GEEL, breed=None)
    onder = Image.new("RGBA", (merk.width + naam.width, max(merk.height, naam.height)), (0, 0, 0, 0))
    onder.alpha_composite(merk, (0, (onder.height - merk.height) // 2))
    onder.alpha_composite(naam, (merk.width, (onder.height - naam.height) // 2))

    # tijdlijn in seconden
    t = 1.0
    start = []
    for i in range(len(kaarten)):
        start.append(t)
        t += 0.8 if i < 2 else 0.52
    t_slot = t + 0.5
    t_merk = t_slot + 0.7
    einde = t_slot + 4.2
    VLUCHT = 0.8

    proc = subprocess.Popen([ff, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                             "-movflags", "+faststart", "-an", sys.argv[2]], stdin=subprocess.PIPE)
    basis = tafel.copy()      # alles wat al ligt
    gelegd = 0
    slot_ligt = False
    for n in range(int(einde * FPS)):
        nu = n / FPS
        # kaarten die klaar zijn met vallen, bakken we in de basis
        while gelegd < len(kaarten) and nu >= start[gelegd] + VLUCHT:
            k = kaarten[gelegd]
            x, y, _ = PLEK[gelegd]
            basis.alpha_composite(k, (round(W * x / 100 - k.width / 2), round(H * y / 100 - k.height / 2)))
            gelegd += 1
        if not slot_ligt and nu >= t_slot + VLUCHT:
            basis.alpha_composite(slot, (round(W / 2 - slot.width / 2), round(H / 2 - slot.height / 2)))
            slot_ligt = True
        beeld = basis.copy()
        for i in range(gelegd, len(kaarten)):
            if nu < start[i]:
                break
            p = uit_ease((nu - start[i]) / VLUCHT)
            k = kaarten[i]
            x, y, _ = PLEK[i]
            kant = 1 if i % 2 else -1
            dx = kant * W * 1.2 * (1 - p)
            dy = (i % 3 - 1) * H * 0.3 * (1 - p)
            px, py = round(W * x / 100 - k.width / 2 + dx), round(H * y / 100 - k.height / 2 + dy)
            plak(beeld, k, px, py)
        if not slot_ligt and nu >= t_slot:
            p = uit_ease((nu - t_slot) / VLUCHT)
            plak(beeld, slot, round(W / 2 - slot.width / 2), round(H / 2 - slot.height / 2 - H * 1.2 * (1 - p)))
        a = max(0, min(1, (nu - 0.3) / 0.6))
        if a > 0:
            plak(beeld, doorzichtig(titel, a), round(W / 2 - titel.width / 2), round(H * 0.105 - titel.height / 2))
        a = max(0, min(1, (nu - t_merk) / 0.6))
        if a > 0:
            plak(beeld, doorzichtig(onder, a), round(W / 2 - onder.width / 2), round(H * 0.895 - onder.height / 2))
        proc.stdin.write(beeld.convert("RGB").tobytes())
    proc.stdin.close()
    if proc.wait() != 0 or not os.path.isfile(sys.argv[2]):
        sys.exit("GEEN FILM: het maken van het videobestand is mislukt.")
    print("Klaar: %s, %d KB, %d foto's, %.0f seconden" % (sys.argv[2], os.path.getsize(sys.argv[2]) // 1024, len(kaarten), einde))


def plak(beeld, laag, x, y):
    """Legt een laag op het beeld, ook als hij deels buiten beeld valt."""
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(beeld.width, x + laag.width), min(beeld.height, y + laag.height)
    if x1 <= x0 or y1 <= y0:
        return
    stuk = laag.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    beeld.alpha_composite(stuk, (x0, y0))


if __name__ == "__main__":
    main()
