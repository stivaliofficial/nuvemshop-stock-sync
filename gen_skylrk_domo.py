# -*- coding: utf-8 -*-
"""SKYLRK DOMO (S) speaker -> skylrk_domo.json (cat 42599235). So a cor disponivel (Powder).
Formula SKYLRK EUR*6.5+3200, preco em 7. Sem tamanho (speaker). Todas as fotos."""
import json
from decimal import Decimal
CAT = 42599235
B = "https://cdn.shopify.com/s/files/1/0631/8214/3667/files/"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
PR = round7(float(Decimal("135") * Decimal("6.5") + Decimal(3200)))
desc = ("O DOMO (S) e uma caixa de som Bluetooth compacta e magnetica da SKYLRK. Acompanha um cordao "
        "(lanyard) removivel na cor correspondente. Conta com Auracast Party Mode, ate 10 horas de reproducao, "
        "alcance sem fio de cerca de 15 metros, compatibilidade com assistente de voz e chamadas viva-voz pelo "
        "microfone embutido. Resistente a agua e poeira (IP67). Recarregavel via USB-C (cabo incluso).")
prod = {
    "name": "SKYLRK DOMO (S) SPEAKER POWDER", "brand": "Skylrk", "marca_header": "SKYLRK", "secao": "ESPECIFICA\u00c7\u00d5ES",
    "color": "Powder", "price_brl": PR, "sizes": ["\u00danico"],
    "images": [B + f"domo-s-powder-{i}.webp" for i in range(1, 5)], "imagens_por_url": True,
    "descricao": desc,
    "caimento_material": ["Caixa de som Bluetooth compacta e magnetica", "Ate 10h de reproducao - alcance ~15m - IP67 (agua/poeira)",
                          "Auracast Party Mode - viva-voz - USB-C (cabo incluso)", "Cordao removivel incluso", "Produto 100% original SKYLRK"],
    "seo_title": "Skylrk Domo (S) - Caixa de Som Bluetooth",
    "seo_description": "DOMO (S) da SKYLRK, caixa de som Bluetooth magnetica, IP67, ate 10h, cor Powder. Original, importado, ate 12x na Stivali."[:160],
    "tags": ["skylrk", "justin bieber", "speaker", "caixa de som", "bluetooth"],
    "category_id": CAT, "weight": 0.6, "stock": 2,
}
json.dump([prod], open("/home/claude/nuvemshop-stock-sync/skylrk_domo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(prod["name"], "| R$", PR, "| fotos:", len(prod["images"]), "| cat", CAT)
