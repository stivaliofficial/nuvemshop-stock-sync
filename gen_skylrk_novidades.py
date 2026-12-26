# -*- coding: utf-8 -*-
"""SKYLRK novidades (cat 42599232). 3 itens, todos disponiveis (so cor disponivel).
Formula EUR*6.5+3200, final 7. Nome EN, descricao PT 3a pessoa, todas as fotos. Roupas: tamanhos BR PP-2GG."""
import json
from decimal import Decimal
CAT = 42599232
CDN = "https://cdn.shopify.com/s/files/1/0631/8214/3667/files/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(3200)))
out = []

# 1) BOXY T-SHIRT - 3 PACK (JET) - PAPER esgotada -> fora. Tamanhos XS-XXL -> PP-2GG
out.append({
    "name": "SKYLRK BOXY T-SHIRT - 3 PACK", "brand": "SKYLRK", "marca_header": "SKYLRK", "secao": "DETALHES",
    "color": "Jet", "price_brl": preco(120),
    "images": [CDN+"SLT158-P0022_FRONT.png", CDN+"SLT158-P0022_BACK.png", CDN+"SLT158-P0022_DETAIL.png"],
    "imagens_por_url": True,
    "descricao": "Camiseta de gola redonda em 100% algodao, com caimento boxy (amplo) e logo SKYLRK bordado na gola esquerda. Vendida em kit com 3 pecas (3-pack).",
    "caimento_material": ["100% algodao", "Caimento boxy (amplo), gola redonda", "Logo SKYLRK bordado na gola esquerda", "Kit com 3 camisetas (3-pack)"],
    "seo_title": "SKYLRK Boxy T-Shirt 3-Pack Jet - Justin Bieber"[:70],
    "seo_description": "Kit 3 camisetas SKYLRK Boxy em 100% algodao, caimento boxy e logo bordado. Marca do Justin Bieber. Original, ate 12x na Stivali."[:160],
    "tags": ["skylrk", "justin bieber", "camiseta", "3 pack", "boxy"],
    "sizes": ["PP", "P", "M", "G", "GG", "2GG"], "category_id": CAT, "weight": 0.6, "stock": 2,
})

# 2) DOMO (S) speaker - POWDER
out.append({
    "name": "SKYLRK DOMO (S) SPEAKER", "brand": "SKYLRK", "marca_header": "SKYLRK", "secao": "DETALHES",
    "color": "Powder", "price_brl": preco(130),
    "images": [CDN+"domo-s-powder-1.webp", CDN+"domo-s-powder-2.webp", CDN+"domo-s-powder-3.webp", CDN+"domo-s-powder-4.webp"],
    "imagens_por_url": True,
    "descricao": "O DOMO (S) e uma caixa de som Bluetooth compacta e magnetica, que acompanha um cordao (lanyard) removivel na mesma cor. Conta com modo Auracast Party, ate 10 horas de reproducao, alcance sem fio de ate 15 metros, compatibilidade com assistentes de voz e chamadas em viva-voz pelo microfone integrado. Resistente a agua e poeira (IP67).",
    "caimento_material": ["Caixa de som Bluetooth magnetica e compacta", "Auracast Party Mode - ate 10h de bateria - alcance ~15m", "Viva-voz e compativel com assistentes de voz", "Resistente a agua e poeira (IP67) + cordao removivel"],
    "seo_title": "SKYLRK DOMO (S) - Caixa de Som Bluetooth Magnetica"[:70],
    "seo_description": "Caixa de som Bluetooth SKYLRK DOMO (S): magnetica, IP67, Auracast, ate 10h. Marca do Justin Bieber. Original, ate 12x na Stivali."[:160],
    "tags": ["skylrk", "justin bieber", "caixa de som", "bluetooth", "domo"],
    "sizes": ["\u00danico"], "category_id": CAT, "weight": 0.4, "stock": 2,
})

# 3) JUICE 1 power bank - 2 cores disponiveis (Melon + Chalk), foto por cor. Outras cores esgotadas.
PJ = preco(79)
out.append({
    "name": "SKYLRK JUICE 1 POWER BANK", "brand": "SKYLRK", "marca_header": "SKYLRK", "secao": "DETALHES",
    "color": "2 cores", "price_brl": PJ,
    "variant_attr": "Cor", "single_attr": True,
    "color_variants": [
        {"cor": "Melon", "price_brl": PJ, "img": CDN+"juice-melon_1_front.png"},
        {"cor": "Chalk", "price_brl": PJ, "img": CDN+"juice-chalk_1_front.png"},
    ],
    "descricao": "O JUICE 1 e um power bank sem fio compacto e magnetico, que gruda na parte de tras do celular e o mantem carregando em movimento. Certificado Qi2, com bateria de 5.000 mAh. Carrega por inducao ou por cabo, pela porta USB-C de entrada e saida. Tem modo trickle charge integrado para carregar fones e outros dispositivos pequenos, e quatro LEDs que mostram a bateria restante. Escolha a cor.",
    "caimento_material": ["Power bank sem fio magnetico", "Certificado Qi2 - bateria de 5.000 mAh", "Carrega por inducao ou cabo USB-C (entrada/saida)", "Modo trickle charge + 4 LEDs de nivel de bateria"],
    "seo_title": "SKYLRK JUICE 1 - Power Bank Magnetico Sem Fio Qi2"[:70],
    "seo_description": "Power bank magnetico sem fio SKYLRK JUICE 1: Qi2, 5.000mAh, USB-C, cores Melon e Chalk. Marca do Justin Bieber. Original, ate 12x na Stivali."[:160],
    "tags": ["skylrk", "justin bieber", "power bank", "carregador", "juice"],
    "sizes": ["\u00danico"], "category_id": CAT, "weight": 0.2, "stock": 2,
})

json.dump(out, open("/home/claude/nuvemshop-stock-sync/skylrk_novidades.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "anuncios | cat", CAT)
for p in out:
    if p.get("color_variants"):
        print("  R$", int(p["price_brl"]), "|", len(p["color_variants"]), "cores (foto por cor) | tam:", "/".join(p["sizes"]), "|", p["name"])
    else:
        print("  R$", int(p["price_brl"]), "|", p["color"], "|", len(p["images"]), "fotos | tam:", "/".join(p["sizes"]), "|", p["name"])
