# -*- coding: utf-8 -*-
"""BAPE Novidades (cat 42709153) - masculino + feminino na mesma categoria.
Formulas (todas terminando em 7): camiseta +2200, sweats +4200, jaqueta +4200, calcado +3800, acessorio +2300.
1 anuncio por produto com todas as cores (foto por cor) + tamanhos. Calcado US->BR (M:+32, F:+30).
Exclui kids e placeholder (dummy-and-gift). Titulo BAPE + nome EN; cor exata."""
import json, re
from decimal import Decimal
CAT = 42709153
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
ADD = {"t-shirt": 2200, "sweats": 4200, "jacket": 4200, "footwear": 3800, "accessories": 2300}
def add_for(cat):
    for k, v in ADD.items():
        if cat.startswith(k): return v
    return 2300
def preco(eur, cat): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(add_for(cat))))
LET = {"2XS": "PPP", "XS": "PP", "S": "P", "M": "M", "L": "G", "XL": "GG", "2XL": "2GG", "3XL": "3GG"}

# linhas verbatim do site: "gen | cat | eur | title | sizes | cor::url;cor::url"
DATA = [
"women | sweats | 429 | BAPE X LISA CAMO LISA SHARK CROPPED FULL ZIP HOODIE LADIES | S/M | PINK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002ZPM732904_PNK_A_11.jpg",
"women | t-shirt | 249 | BAPE X LISA FOOTBALL CROPPED LS TEE LADIES | XS/S/M | WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LTM732902_WHT_A_3.jpg",
"women | t-shirt | 99 | BAPE X LISA BABY LISA TEE LADIES | XS/S | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002TEM732905_BLK_A_8.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002TEM732905_WHT_A_11.jpg",
"women | accessories-bags | 249 | BAPE X LISA CAMO BABY LISA PLUSH DOLL DAYPACK LADIES | F | PINK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002BAM732902_PNK_A_8.jpg",
"women | accessories-other-accessories | 29 | BAPE X LISA BABY LISA KEYCHAIN | F | PINK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002GDM732905_PNK_A_4.jpg",
"men | sweats | 239 | CLASSIC COLLEGE PULLOVER HOODIE | S/M/L/XL/2XL/3XL | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001PPM701002_BLK_A_2.jpg;GREY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001PPM701002_GRA_A_5.jpg;NAVY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001PPM701002_NVY_A_4.jpg",
"men | sweats | 249 | BAPE LOGO HALF ZIP BOA RELAXED FIT CREWNECK SWEATSHIRT | S/M/L/XL/2XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001SWM801308_GRN_A_5.jpg;GREY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001SWM801308_GRA_A_7.jpg",
"men | jacket | 1159 | BAPE X PALACE BABY MILO RELAXED FITVARSITY JACKET | S/M | NAVY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002HJM731901_NVY_A.jpg",
"men | t-shirt | 95 | BAPE X AVENGERS: DOOMSDAY COLLABORATION AVENGERS TEE | S/M/2XL | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001TEM731924_BLK_A.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001TEM731924_WHT_A.jpg",
"women | footwear | 299 | BAPE X AVENGERS: DOOMSDAY BAPE STA LADIES | US 4 / UK 3.5/US 5 / UK 4.5/US 6 / UK 5.5 | GREY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM732909_GRA_B.jpg",
"men | sweats | 339 | HEAVY WASHED COLLEGE ZIP HOODIE | S/M/L/XL/2XL | GREY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM801325_GRA_A_2.jpg;IVORY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM801325_IVY_A_2.jpg",
"women | footwear | 299 | BAPE STA #8 LADIES | US 5 / UK 4.5/US 6 / UK 5.5 | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM802325_BLK_B_e71975d4-e197-470d-88be-0dd66ce0a3ba.jpg;PINK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM802325_PNK_B.jpg",
"men | sweats | 449 | BAPE X DISNEY ABC CAMO SHARK RELAXED FIT FULL ZIP HOODIE | S/M/L/XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM731906_GRN_A_4.jpg",
"men | sweats | 429 | BAPE X DISNEY MILOGRAM RELAXED FIT FULL ZIP HOODIE | S/M/L | IVORY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002ZPM731901_IVY_A_6.jpg",
"women | sweats | 429 | BAPE X DISNEY ABC CAMO SHARK WIDE CROPPED FULL ZIP HOODIE LADIES | XS/S/M | PINK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM732901_PNK_A_6.jpg",
"women | footwear | 299 | BAPE STA #1 LADIES | US 5 / UK 4.5/US 6 / UK 5.5 | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM802301_BLK_B_2.jpg;BLUE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM802301_BLU_B_2.jpg;PURPLE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM802301_PUR_B_2.jpg",
"men | footwear | 299 | BAPE STA #1 MENS | US 7 / UK 6/US 8 / UK 7/US 10 / UK 9/US 11 / UK 10/US 12 / UK 11/US 9 / UK 8/US 13 / UK 12 | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM801301_BLK_B_4.jpg;BLUE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM801301_BLU_B_5.jpg;PURPLE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001FWM801301_PUR_B_5.jpg",
"men | jacket | 549 | HYBRID CAMO DOWN JACKET | S/M/L/2XL/XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001DNM801307_GRN_A_2.jpg;MULTI::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001DNM801307_MUL_B_3.jpg",
"women | footwear | 299 | EU BAPE STA #1 LADIES | US 4 / UK 3.5/US 5 / UK 4.5/US 6 / UK 5.5 | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/Bape4446x1_c8ea5724-12a5-4f2d-b637-426e0ab1deaa.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/Bape4448x1_4494f42b-290c-4837-999e-952192b87d20.jpg",
"men | footwear | 299 | EU BAPE STA #1 MENS | US 7 / UK 6/US 8 / UK 7/US 9 / UK 8/US 11 / UK 10 | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/Bape4446x1.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/Bape4448x1.jpg",
"men | jacket | 409 | 1ST CAMO SHERPA JACKET | S/M/L/XL/2XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LJM801318_GRN_A.jpg;YELLOW::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LJM801318_YEL_A.jpg",
"men | sweats | 339 | 1ST CAMO THERMAL ONE POINT WAFFLE ZIP UP HOODIE | S/M/L/2XL/XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM801006_GRN_A_3.jpg;YELLOW::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM801006_YEL_A.jpg",
"men | jacket | 519 | 1ST CAMO SHARK BOA HOODIE JACKET | S/M/L/XL/2XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LJM701011_GRN_A_3.jpg",
"men | jacket | 539 | SHARK FUR HOODIE JACKET | S/M/L/XL | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LJM701010_BLK_A_2.jpg",
"men | t-shirt | 95 | 1ST CAMO COLLEGE TEE | XL/2XL/3XL | BLACK X GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001TEM801012_BK0_A_4.jpg;WHITE X YELLOW::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001TEM801012_WHD_A_2.jpg",
"men | jacket | 419 | 1ST CAMO TRACK JACKET | S/M/L/XL/2XL | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LJM801309_GRN_A_2.jpg;YELLOW::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001LJM801309_YEL_A_2.jpg",
"men | sweats | 495 | MAP CAMO SHARK RELAXED FIT FULL ZIP HOODIE MENS | L/XL/2XL/S/M | GREEN::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPL301001_GRN_A.jpg;MULTI::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPL301001_MUL_A_1_245264cd-dc11-4388-b842-dc4246f1d719.jpg;RED::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPL301001_RED_A_1.jpg",
"men | accessories-socks | 25 | BAPE GRAPHIC PATTERN SOCKS | M | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001SOM701002_BLK_A_7.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001SOM701002_WHT_A_8.jpg",
"men | t-shirt | 85 | BABY MILO TEE | XL/M/L | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002TEM301001_BLK_A_8.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/002TEM301001_WHT_A_3.jpg",
"men | accessories-other-accessories | 69 | BAPE STA TRUNKS | M | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001UWM701002_BLK_A_4.jpg;GREY::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001UWM701002_GRA_A_2.jpg",
"men | sweats | 469 | CITY CAMO REVERSIBLE SHARK FULL ZIP HOODIE | S/M/L/XL/2XL | BLACK::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM701002_BLK_A.jpg;WHITE::https://cdn.shopify.com/s/files/1/0691/3110/8577/files/001ZPM701002_WHT_A.jpg",
]

def conv_sizes(gen, cat, raw):
    if cat.startswith("accessories"):
        return ["\u00danico"]
    if cat == "footwear":
        add = 32 if gen == "men" else 30
        out = []
        for us in re.findall(r"US\s*(\d+(?:\.\d+)?)", raw):
            br = float(us) + add
            out.append(str(int(br)) if br == int(br) else str(br))
        # ordena numerico
        return sorted(dict.fromkeys(out), key=lambda s: float(s)) or ["\u00danico"]
    # apparel: letras
    out = []
    for s in raw.split("/"):
        s = s.strip()
        out.append(LET.get(s, s if s else "\u00danico"))
    # ordem PP..3GG
    order = ["PPP", "PP", "P", "M", "G", "GG", "2GG", "3GG"]
    return sorted(dict.fromkeys(out), key=lambda x: order.index(x) if x in order else 99)

TIPO = {"t-shirt": ("Camiseta", "Camiseta de algodao com estampa caracteristica da marca."),
        "sweats": ("Moletom / Hoodie", "Moletom de tecido encorpado e felpado, com a estetica icone da BAPE."),
        "jacket": ("Jaqueta", "Jaqueta com acabamento premium e design assinatura da BAPE."),
        "footwear": ("Tenis BAPE STA", "Tenis BAPE STA, icone da marca, em couro com a estrela lateral."),
        "accessories": ("Acessorio", "Acessorio autentico da BAPE (A Bathing Ape).")}
def tipo_of(cat):
    for k in TIPO:
        if cat.startswith(k): return TIPO[k]
    return TIPO["accessories"]

out = []
for line in DATA:
    gen, cat, eur, title, rawsz, colstr = line.split(" | ", 5)
    eur = float(eur)
    PR = preco(eur, cat)
    sizes = conv_sizes(gen, cat, rawsz)
    colors = [(c.split("::")[0].strip(), c.split("::")[1].strip()) for c in colstr.split(";")]
    cvs = [{"cor": cor, "price_brl": PR, "img": u, "sizes": sizes} for cor, u in colors]
    nome = title if title.upper().startswith("BAPE") else "BAPE " + title
    tipo_label, tipo_txt = tipo_of(cat)
    cores_txt = ", ".join(c for c, _ in colors)
    desc = f"{title} da BAPE (A Bathing Ape). {tipo_txt} Peca autentica do streetwear japones. Escolha a cor e o tamanho. Cores: {cores_txt}."
    out.append({
        "name": nome, "brand": "BAPE", "marca_header": "BAPE", "secao": "DETALHES",
        "color": f"{len(colors)} cor(es)", "price_brl": PR,
        "variant_attr": "Cor", "variant_attr2": "Tamanho", "single_attr": False,
        "color_variants": cvs,
        "descricao": desc,
        "caimento_material": [tipo_label, tipo_txt, f"{len(colors)} cor(es): {cores_txt}", "Peca 100% original BAPE (A Bathing Ape)"],
        "seo_title": (nome[:60] + " - BAPE")[:70],
        "seo_description": (f"{title} da BAPE. {tipo_label}. Original, importado, em ate 12x na Stivali.")[:160],
        "tags": ["bape", "a bathing ape", "novidades", gen],
        "sizes": sizes, "category_id": CAT, "weight": 0.6 if cat in ("jacket", "sweats") else 0.3, "stock": 2,
    })

json.dump(out, open("/home/claude/nuvemshop-stock-sync/bape_novidades.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} anuncios | cat {CAT} | end-7:{all(int(p['price_brl'])%10==7 for p in out)}")
for p in out:
    print(f"  R$ {p['price_brl']:>7.0f} | {len(p['color_variants'])}c | {'/'.join(p['sizes'])[:28]:28} | {p['name'][:46]}")
