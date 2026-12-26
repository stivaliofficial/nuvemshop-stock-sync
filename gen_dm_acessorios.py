# -*- coding: utf-8 -*-
"""DR. MARTENS acessorios (cat 37386830). Chaveiros e pulseiras.
Consolidados por produto (foto por cor). Formula EUR*6.5+1477, final 7. Nome EN, desc PT 3a pessoa."""
import json
from decimal import Decimal
CAT = 37386830
IMG = "https://cdn.media.amplience.net/i/drmartens/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(1477)))
def im(code): return IMG + "NX_" + code + ".80?w=1200&fmt=jpg&qlt=85"
PKEY = preco(25)   # chaveiros
PWB = preco(14)    # pulseiras
out = []

def prod(name, preco_brl, cvs, descricao, bullets, seo_t, seo_d, weight=0.1):
    out.append({
        "name": name, "brand": "Dr Martens", "marca_header": "DR. MARTENS", "secao": "DETALHES",
        "color": "cores", "price_brl": preco_brl,
        "variant_attr": "Cor", "single_attr": True, "color_variants": cvs,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": ["dr martens", "acessorios", "chaveiro", "pulseira"],
        "sizes": ["\u00danico"], "category_id": CAT, "weight": weight, "stock": 2,
    })

# 1) Heart & Tassel Keychain (Black, DMS Red)
prod("DR. MARTENS HEART & TASSEL KEYCHAIN", PKEY,
    [{"cor": "Black", "price_brl": PKEY, "img": im("43625001")},
     {"cor": "DMS Red", "price_brl": PKEY, "img": im("43625600")}],
    "Chaveiro Heart & Tassel da Dr. Martens em Smooth Leather, com coracoes e borlas de couro removiveis e argola para chaves com os detalhes DM's. O Smooth Leather e um couro de nerf corrigido, macio e durável. Escolha a cor.",
    ["Chaveiro com coracoes e borlas de couro removiveis", "Smooth Leather com detalhes DM's", "Argola para chaves", "Produto 100% original Dr. Martens"],
    "Dr. Martens Heart & Tassel Keychain - Chaveiro de Couro",
    "Chaveiro Heart & Tassel da Dr. Martens em Smooth Leather, coracoes e borlas removiveis. Original, importado, ate 12x na Stivali.")

# 2) Logo Wristband (Black, DMS Pink)
prod("DR. MARTENS LOGO WRISTBAND", PWB,
    [{"cor": "Black", "price_brl": PWB, "img": im("43629001")},
     {"cor": "DMS Pink", "price_brl": PWB, "img": im("43629650")}],
    "Pulseira (wristband) com logo AirWair da Dr. Martens, em faixa trancada com argola prateada para chaves e os detalhes DM's. Removivel e versatil. Escolha a cor.",
    ["Pulseira AirWair em faixa trancada", "Argola prateada para chaves", "Detalhes DM's - removivel", "Produto 100% original Dr. Martens"],
    "Dr. Martens Logo Wristband - Pulseira AirWair",
    "Pulseira Logo AirWair da Dr. Martens, faixa trancada com argola para chaves. Original, importado, ate 12x na Stivali.")

# 3) Carabiner Keychain (Amber Tan)
prod("DR. MARTENS CARABINER KEYCHAIN", PKEY,
    [{"cor": "Amber Tan", "price_brl": PKEY, "img": im("43626201")}],
    "Chaveiro Carabiner da Dr. Martens em couro Mayhem, com mosquetao, argola para chaves e pulseira AirWair trancada, com os detalhes DM's. O couro Mayhem tem nerf corrigido para um acabamento liso.",
    ["Chaveiro com mosquetao (carabiner)", "Couro Mayhem com detalhes DM's", "Pulseira AirWair trancada + argola", "Produto 100% original Dr. Martens"],
    "Dr. Martens Carabiner Keychain - Chaveiro Mosquetao",
    "Chaveiro Carabiner da Dr. Martens em couro Mayhem, com mosquetao e pulseira AirWair. Original, importado, ate 12x na Stivali.")

json.dump(out, open("/home/claude/nuvemshop-stock-sync/dm_acessorios.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "anuncios | cat", CAT)
for p in out:
    print("  R$", int(p["price_brl"]), "|", len(p["color_variants"]), "cor(es) |", p["name"])
