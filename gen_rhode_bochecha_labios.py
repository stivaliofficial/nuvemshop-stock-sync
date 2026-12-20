# -*- coding: utf-8 -*-
"""RHODE - categoria Bochecha + Labios (cat 41851829). Mix peca unica + 1 combo.
Lip Boost = combo_color (dropdown Aroma, foto por aroma). As demais = pecas unicas.
Fotos originais do anuncio (capa da Rhode)."""
import json
from decimal import Decimal
CAT = 41851829
B = "https://cdn.shopify.com/s/files/1/0606/5451/8510/files/"
def preco(eur): return float(Decimal(str(eur)) * Decimal("6.5") + Decimal(320))
TAGS = ["rhode", "hailey bieber", "bochecha", "labios", "beleza"]
out = []

# 1) LIP BOOST - combo com 3 aromas (foto por aroma)
PB = preco(30)  # 515
out.append({
    "name": "RHODE PEPTIDE LIP BOOST", "brand": "Rhode", "marca_header": "RHODE", "secao": "BENEF\u00cdCIOS",
    "color": "3 aromas", "price_brl": PB,
    "variant_attr": "Aroma", "single_attr": True,
    "color_variants": [
        {"cor": "Cherry Vanilla Cola", "price_brl": PB, "img": B + "lip-boost-cherry-cola-main_ec561080-6b4c-401a-b0c2-bc4f37be7c71.png"},
        {"cor": "Sugarmint", "price_brl": PB, "img": B + "main-png-plb-sugarmint.png"},
        {"cor": "Sem Aroma", "price_brl": PB, "img": B + "main-png-plb-unscented.png"},
    ],
    "descricao": "O Peptide Lip Boost da Rhode e uma mascara labial plumping de textura encorpada que realca o volume dos labios instantaneamente e ao longo do tempo. A formula balmy entrega uma sensacao confortavel e deixa os labios macios e preenchidos. Escolha o aroma: Cherry Vanilla Cola (edicao limitada), Sugarmint ou Sem Aroma.",
    "caimento_material": ["Mascara labial plumping (lip mask)", "Realca o volume instantaneamente e ao longo do tempo", "3 aromas: Cherry Vanilla Cola, Sugarmint e Sem Aroma", "Produto 100% original Rhode (Hailey Bieber)"],
    "seo_title": "Rhode Peptide Lip Boost - 3 aromas", "seo_description": "Peptide Lip Boost da Rhode, mascara labial plumping. Cherry Vanilla Cola, Sugarmint ou sem aroma. Original, importado, ate 12x."[:160],
    "tags": TAGS, "sizes": ["\u00danico"], "category_id": CAT, "weight": 0.1, "stock": 4,
})

def unica(name, eur, cover_imgs, descricao, bullets, seo_t, seo_d, cor, weight=0.1):
    out.append({
        "name": name, "brand": "Rhode", "marca_header": "RHODE", "secao": "BENEF\u00cdCIOS",
        "color": cor, "price_brl": preco(eur), "sizes": ["\u00danico"],
        "images": [B + n for n in cover_imgs], "imagens_por_url": True,
        "descricao": descricao, "caimento_material": bullets,
        "seo_title": seo_t[:70], "seo_description": seo_d[:160],
        "tags": TAGS, "category_id": CAT, "weight": weight, "stock": 3,
    })

# 2) LIP TINT TOAST (sem aroma)
unica("RHODE PEPTIDE LIP TINT TOAST (SEM AROMA)", 26,
    ["toast-flatlay-square.png", "PDP-Toast-1-mobile_1a57d9f8-1c47-4288-a154-d62a002229ba.jpg", "Mobile-ToastGrid-1.jpg", "PDP-Toast-2-mobile_ccb614b0-23b8-419f-a992-c6dfdf2f4897.jpg", "toast_1067ae46-555c-4eae-aa3f-630524e09b10.jpg"],
    "Peptide Lip Tint no tom Toast da Rhode: formula nutritiva com leve cor que hidrata e repoe os labios, deixando um acabamento glossy de alto brilho. Versao sem aroma. 10 ml / 0,3 fl oz.",
    ["Peptide Lip Tint tom Toast - versao SEM AROMA", "Hidrata e repoe os labios", "Acabamento glossy de alto brilho", "Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Peptide Lip Tint Toast (sem aroma)",
    "Peptide Lip Tint tom Toast da Rhode, sem aroma. Hidratacao e brilho glossy. Original, importado, em ate 12x na Stivali.", "Toast")

# 3) POCKET PLUSH BALDWIN
unica("RHODE POCKET PLUSH BALDWIN", 21,
    ["baldwin-main.png", "plush-baldwin-hero1-mobile.png", "plush-baldwin-hero2-mobile.png", "plush-baldwin-hero3-mobile.png"],
    "Pocket Plush no tom Baldwin da Rhode: um mini blush matte de edicao limitada, vestido de navy. Derrete nas bochechas e labios para um rubor aveludado, com formula leve e cremosa que constroi cor matte suave e deixa a pele hidratada.",
    ["Mini blush matte (edicao limitada navy)", "Rubor aveludado buildable", "Formula leve e cremosa que hidrata", "Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Plush Baldwin - mini blush matte",
    "Pocket Plush tom Baldwin da Rhode, mini blush matte (edicao limitada). Original, importado, em ate 12x na Stivali.", "Baldwin")

# 4) POCKET BRUSH
unica("RHODE POCKET BRUSH", 36,
    ["brush-main.png", "FINAL-brush-hero1-mobile.jpg", "brush-hero2-mobile.jpg", "FINAL-brush-hero3-mobile.jpg"],
    "Pincel compacto da Rhode, feito para esfumar com facilidade onde voce estiver. O tamanho de bolso cabe na bolsa para retoques rapidos: use a ponta angulada para esfumar o bronzer e a ponta arredondada para difundir o blush. 5,1 pol de comprimento.",
    ["Pincel compacto de bolso", "Ponta angulada para bronzer, arredondada para blush", "Ideal para retoques on-the-go", "Produto 100% original Rhode (Hailey Bieber)"],
    "Rhode Pocket Brush - pincel compacto",
    "Pocket Brush da Rhode, pincel compacto para esfumar bronzer e blush. Original, importado, em ate 12x na Stivali.", "unico", weight=0.08)

json.dump(out, open("/home/claude/nuvemshop-stock-sync/rhode_bochecha_labios.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(out)} produtos | cat {CAT}")
for p in out:
    t = str(len(p["color_variants"])) + " aromas" if p.get("color_variants") else "unica"
    print(f"  R$ {p['price_brl']:>7.2f} | {t:8} | {p['name']}")
