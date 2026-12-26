# -*- coding: utf-8 -*-
"""DR. MARTENS x SUPREME - 1461 Supreme Woven Nappa Lux Shoe (cat 37386832).
1 anuncio, cores selecionaveis (foto por cor), so tamanhos disponiveis. Numeracao EU (padrao DM).
Formula EUR*6.5+3100, final 7. Nome EN, descricao PT 3a pessoa. Black 001 esgotado -> fora."""
import json
from decimal import Decimal
CAT = 37386832
IMG = "https://cdn.media.amplience.net/i/drmartens/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
PR = round7(float(Decimal("208") * Decimal("6.5") + Decimal(3100)))
def im(code): return IMG + "NX_" + code + ".80?w=1200&fmt=jpg&qlt=85"

desc = ("A icone 1461 da Dr. Martens ganha uma nova versao em parceria com a Supreme. O cabedal e tecido "
        "a mao, fileira por fileira, em couro Nappa Lux macio e liso, com os tres ilhoses classicos. Traz "
        "etiqueta com o logo Supreme na lateral e palmilha com co-branding das duas marcas. A sola DMS tem "
        "acabamento welted (costura Goodyear) com welt liso. Uma edicao de colecionador que une a construcao "
        "original da Dr. Martens ao DNA da Supreme. Escolha a cor e o tamanho disponiveis.")
prod = {
    "name": "DR. MARTENS 1461 SUPREME WOVEN NAPPA LUX SHOE", "brand": "Dr Martens",
    "marca_header": "DR. MARTENS x SUPREME", "secao": "CARACTER\u00cdSTICAS",
    "color": "2 cores", "price_brl": PR,
    "variant_attr": "Cor", "variant_attr2": "Tamanho", "single_attr": False,
    "color_variants": [
        {"cor": "Black and White \u2014 Nappa Lux", "price_brl": PR, "img": im("43505002"), "sizes": ["36"]},
        {"cor": "Plum Purple \u2014 Nappa Lux", "price_brl": PR, "img": im("43505500"), "sizes": ["37", "40"]},
    ],
    "descricao": desc,
    "caimento_material": ["Colab Dr. Martens x Supreme (edicao limitada)", "Cabedal tecido a mao em couro Nappa Lux",
                          "3 ilhoses, logo Supreme na lateral, palmilha co-branded", "Sola DMS welted (costura Goodyear)",
                          "Numeracao europeia (EU) \u00b7 Produto 100% original Dr. Martens"],
    "seo_title": "Dr. Martens x Supreme 1461 Woven Nappa Lux - Collab"[:70],
    "seo_description": ("Dr. Martens x Supreme 1461 Woven Nappa Lux: colab 2026 em couro tecido a mao, edicao limitada. Original, importado, ate 12x na Stivali.")[:160],
    "tags": ["dr martens", "supreme", "colab", "1461", "nappa lux", "edicao limitada", "2026"],
    "sizes": ["36", "37", "40"], "category_id": CAT, "weight": 0.9, "stock": 1,
}
json.dump([prod], open("/home/claude/nuvemshop-stock-sync/dm_supreme.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(prod["name"], "| R$", PR, "| cores:", len(prod["color_variants"]))
for cv in prod["color_variants"]:
    print("  ", cv["cor"], "-> tam", cv["sizes"])
