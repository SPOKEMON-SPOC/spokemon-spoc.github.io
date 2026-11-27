"""Images d'aperçu LinkedIn (1200 × 627, ratio 1,91:1) : une pour le site, une par article.

Lancer après avoir ajouté ou renommé un article :
    python outils/og.py
Écrit public/og/defaut.png et public/og/<article>.png. Demande Pillow (pip install pillow).
Polices : celles de Windows (Bahnschrift, Segoe UI) ; ailleurs, une police par défaut.
"""

import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parents[1]
JOURNAL = RACINE / "src" / "content" / "journal"
SORTIE = RACINE / "public" / "og"
LOGO = RACINE / "public" / "img" / "spokemon.png"
L, H = 1200, 627
NUIT, NUIT2, OR, CLAIR, DOUX = "#0B1730", "#13244A", "#E3B23C", "#E8ECF5", "#93A0BD"
POLES = {"meca": ("Mécanique", "#F2A93B"), "elec": ("Électronique", "#27A9D8"),
         "info": ("Informatique", "#7CCB5E"), "equipe": ("Équipe", OR)}


def police(noms, taille):
    for nom in noms:
        for dossier in (Path("C:/Windows/Fonts"), Path("/usr/share/fonts/truetype/dejavu")):
            p = dossier / nom
            if p.exists():
                f = ImageFont.truetype(str(p), taille)
                if nom.lower().startswith("bahnschrift"):
                    try:
                        f.set_variation_by_name("Bold Condensed")
                    except Exception:
                        pass
                return f
    return ImageFont.load_default(taille)


def titre_police(t):
    return police(["bahnschrift.ttf", "DejaVuSans-Bold.ttf"], t)


def texte_police(t):
    return police(["segoeui.ttf", "DejaVuSans.ttf"], t)


def couper(draw, texte, f, largeur):
    lignes, ligne = [], ""
    for mot in texte.split():
        essai = (ligne + " " + mot).strip()
        if draw.textlength(essai, font=f) <= largeur:
            ligne = essai
        else:
            lignes.append(ligne)
            ligne = mot
    lignes.append(ligne)
    return lignes


def fond():
    im = Image.new("RGB", (L, H), NUIT)
    d = ImageDraw.Draw(im)
    for r in (180, 260, 350, 450):
        d.ellipse((L - 170 - r, H + 40 - r, L - 170 + r, H + 40 + r), outline=NUIT2, width=3)
    logo = Image.open(LOGO).convert("RGBA")
    logo.thumbnail((300, 150))
    im.paste(logo, (70, 56), logo)
    return im, d


def carte(titre, surtitre, couleur, sous_titre=None):
    im, d = fond()
    d.rectangle((70, 236, 76, 236 + 220), fill=couleur)
    d.text((100, 232), surtitre.upper(), font=texte_police(26), fill=couleur)
    f = titre_police(72)
    y = 275
    for ligne in couper(d, titre.upper(), f, 980)[:3]:
        d.text((100, y), ligne, font=f, fill=CLAIR)
        y += 78
    if sous_titre:
        d.text((100, H - 70), sous_titre, font=texte_police(26), fill=DOUX)
    return im


def lire(md):
    t = md.read_text(encoding="utf-8")
    entete = re.match(r"^---\n(.*?)\n---", t, re.S).group(1)
    champs = {}
    for l in entete.splitlines():
        if ":" in l:
            k, v = l.split(":", 1)
            champs[k.strip()] = v.strip().strip('"')
    return champs


def main():
    SORTIE.mkdir(parents=True, exist_ok=True)
    carte("Le bras qui pose un capteur du CEA face à une paroi", "Projet SPOC · IMT Mines Alès × CEA", OR,
          "spokemon-spoc.github.io").save(SORTIE / "defaut.png", optimize=True)
    n = 0
    for md in sorted(JOURNAL.glob("*.md")):
        c = lire(md)
        nom, couleur = POLES.get(c.get("pole", "equipe"), POLES["equipe"])
        sur = f"Journal de bord · {nom}" + (" · ce qui a cassé" if c.get("casse") == "true" else "")
        carte(c["titre"], sur, couleur, "spokemon-spoc.github.io").save(SORTIE / f"{md.stem}.png", optimize=True)
        n += 1
    print(f"{n + 1} images dans {SORTIE}")


if __name__ == "__main__":
    sys.exit(main())
