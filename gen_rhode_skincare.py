# -*- coding: utf-8 -*-
"""RHODE - categoria Skincare (cat 41851277).
Caffeine Reset (2 tamanhos), Full Rhode Kit (set fixo, reaproveitado), Lip Boost (2 aromas).
Lip Boost Set esgotado -> fora. Full Kit e Lip Boost tambem ficam nas suas categorias antigas."""
import json
from decimal import Decimal
CAT = 41851277
CAT_COMBO = 41852690
CAT_PARA_LEVAR = 41853427
CAT_BOCHECHA = 41851829
B = "https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur)) * Decimal("6.5") + Decimal(320))
TAGS = ["rhode", "hailey bieber", "skincare", "beleza"]
out = []

# 1) CAFFEINE RESET (2 tamanhos)
out.append({
    "name": "RHODE CAFFEINE RESET", "brand": "Rhode", "marca_header": "RHODE", "secao": "BENEF\u00cdCIOS",
    "color": "opcoes", "price_brl": 645.0,
    "variant_attr": "Tamanho", "single_attr": True,
    "color_variants": [
        {"cor": "Big (1.7 fl oz)", "price_brl": 645.0, "img": B + "main-png-caffeine-reset.png"},
        {"cor": "Little (0.7 fl oz)", "price_brl": 508.5, "img": B + "little-caffeine-reset-main.png"},
    ],
    "descricao": "Caffeine Reset da Rhode: mascara-creme esculpente com formula rica em cafeina que desperta a pele cansada. Desincha e proporciona um efeito estimulante, deixando o rosto com aparencia mais lifted, menos inchado e mais desperto em minutos. Disponivel em dois tamanhos.",
    "caimento_material": ["Mascara-creme com cafeina", "Desincha e da efeito lifted", "2 tamanhos: Big (1.7 fl oz) e Little (0.7 fl oz)", "Produto 100% original Rhode (Hailey Bieber)"],
    "seo_title": "Rhode Caffeine Reset - 2 tamanhos",
    "seo_description": "Caffeine Reset da Rhode, mascara-creme com cafeina que desincha. 2 tamanhos. Original, importado, ate 12x."[:160],
    "tags": TAGS, "sizes": ["\u00danico"], "category_id": CAT, "weight": 0.2, "stock": 3,
})

# 2) FULL RHODE KIT (set fixo) - reaproveita de rhode_combos.json, entra tambem em Skincare
fk = [p for p in json.load(open("/home/claude/nuvemshop-stock-sync/rhode_combos.json")) if p["name"] == "RHODE FULL RHODE KIT"][0]
fk["category_id"] = CAT
fk["category_ids"] = [CAT_COMBO, CAT]
fk["tags"] = TAGS
out.append(fk)

# 3) PEPTIDE LIP BOOST (2 aromas) - nas categorias Skincare + Para Levar + Bochecha
out.append({
    "name": "RHODE PEPTIDE LIP BOOST", "brand": "Rhode", "marca_header": "RHODE", "secao": "BENEF\u00cdCIOS",
    "color": "opcoes", "price_brl": 515.0,
    "variant_attr": "Aroma", "single_attr": True,
    "color_variants": [
        {"cor": "Sugarmint", "price_brl": 515.0, "img": B + "main-png-plb-sugarmint.png"},
        {"cor": "Sem Aroma", "price_brl": 515.0, "img": B + "main-png-plb-unscented.png"},
    ],
    "descricao": "Mascara labial plumping da Rhode que realca o volume dos labios instantaneamente e ao longo do tempo. Formula balmy de toque confortavel. Escolha o aroma: Sugarmint ou Sem Aroma.",
    "caimento_material": ["Mascara labial plumping", "Realca o volume dos labios", "2 aromas: Sugarmint e Sem Aroma", "Produto 100% original Rhode (Hailey Bieber)"],
    "seo_title": "Rhode Peptide Lip Boost - 2 aromas",
    "seo_description": "Peptide Lip Boost da Rhode, mascara labial plumping. Sugarmint ou sem aroma. Original, importado, ate 12x."[:160],
    "tags": TAGS, "sizes": ["\u00danico"], "category_id": CAT,
    "category_ids": [CAT, CAT_PARA_LEVAR, CAT_BOCHECHA], "weight": 0.1, "stock": 4,
})

json.dump(out, open("/home/claude/nuvemshop-stock-sync/rhode_skincare.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} produtos | cat {CAT} (Lip Boost Set esgotado -> fora)")
for p in out:
    if p.get("color_variants"): t = f"{len(p['color_variants'])} opcoes"
    else: t = "fixo/set"
    print(f"  R$ {p['price_brl']:>8.2f} | {t:9} | {p['name']} | cats={p.get('category_ids',[p['category_id']])}")
