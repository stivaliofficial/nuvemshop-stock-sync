# -*- coding: utf-8 -*-
"""DR. MARTENS acessorios - lote 2 (cat 37386830). 8 itens distintos, cada um 1 anuncio com todas as fotos.
Formula EUR*6.5+1477, final 7. Nome EN, descricao PT 3a pessoa. Numeracao: unico (sem tamanho)."""
import json
from decimal import Decimal
CAT = 37386830
IMG = "https://cdn.media.amplience.net/i/drmartens/NX_"
def round7(x):
    n = int(round(x)); off = (n - 7) % 10; low = n - off; high = low + 10
    return float(low if (n - low) <= (high - n) else high)
def preco(eur): return round7(float(Decimal(str(eur)) * Decimal("6.5") + Decimal(1477)))
def gal(code, sufs): return [IMG + code + "." + str(s) + "?w=1200&fmt=jpg&qlt=85" for s in sufs]

itens = [
 dict(code="43190600", eur=20, name="DR. MARTENS HEART COIN PURSE", color="DMS Red",
   sufs=[80,81,82,83,84,85],
   desc="Monedero (porta-moedas) com formato de coracao da Dr. Martens, com brilho leve e enganche para chaveiro. Resistente e cheio de personalidade, foi desenhado para guardar objetos pequenos e pode ser preso onde quiser.",
   bul=["Formato de coracao com brilho leve", "Enganche para chaveiro", "Produto 100% original Dr. Martens"]),
 dict(code="41458650", eur=40, name="DR. MARTENS KEYRING COIN PURSE", color="DMS Pink",
   sufs=[80,81,82,83,84],
   desc="O menor acessorio da Dr. Martens ate hoje: um porta-moedas chaveiro de silhueta quadrada, com brilho sutil e fecho de fivela. Leva o selo da marca nos minimos detalhes e se engancha com facilidade.",
   bul=["Silhueta quadrada com brilho sutil", "Fecho de fivela + enganche para chaveiro", "Produto 100% original Dr. Martens"]),
 dict(code="42811600", eur=20, name="DR. MARTENS CARD HOLDER II SLG OXFORD RUB OFF", color="Cherry Red",
   sufs=[80,81,82,83,84,88],
   desc="A versao mais depurada e minimalista do porta-cartoes da Dr. Martens, com 3 compartimentos. Feito em Oxford Rub Off, material sintetico vegano com acabamento sutil, pensado para levar no bolso.",
   bul=["Porta-cartoes com 3 compartimentos", "Oxford Rub Off - material sintetico vegano", "Produto 100% original Dr. Martens"]),
 dict(code="41430001", eur=40, name="DR. MARTENS LEATHER HEART COIN PURSE", color="Black",
   sufs=[80,81,82,83,84,85],
   desc="Porta-moedas chaveiro de couro em formato de coracao da Dr. Martens, que une estetica, praticidade e a robustez da marca. Feito em couro rigido Kiev, uma versao levemente mais polida do couro classico.",
   bul=["Formato de coracao em couro Kiev", "Enganche para chaveiro", "Produto 100% original Dr. Martens"]),
 dict(code="44053601", eur=3.5, name="DR. MARTENS JUNGLE LACES 90CM", color="Cherry Red",
   sufs=[80,81,82,83],
   desc="Cadarcos da Dr. Martens com 90 cm, ideais para modelos de 4 a 5 ilhoses. O estampado Jungle da um ar novo as botas e e o toque final de estilo.",
   bul=["90 cm - ideais para 4 a 5 ilhoses", "Estampado Jungle", "Produto 100% original Dr. Martens"]),
 dict(code="43139001", eur=4.2, name="DR. MARTENS SATIN LEOPARD PRINT LACES 90CM", color="Black + Leopard Print",
   sufs=[80,81,82,83],
   desc="Cadarcos de cetim da Dr. Martens com 90 cm e estampado de leopardo, ideais para modelos de 4 a 5 ilhoses. Um acabamento marcante para renovar as botas.",
   bul=["90 cm - ideais para 4 a 5 ilhoses", "Cetim com estampado de leopardo", "Produto 100% original Dr. Martens"]),
 dict(code="43242650", eur=9.8, name="DR. MARTENS SATIN FRILL FLUFFY SOCKS", color="Dusty Rose",
   sufs=[80,81,82,83],
   desc="Meias da Dr. Martens em mistura de algodao organico, com babado, desenhadas para usar com as botas e sapatos da marca. Ganham destaque sobre as solas caracteristicas.",
   bul=["Mistura de algodao organico", "Detalhe de babado (frill)", "Produto 100% original Dr. Martens"]),
 dict(code="AD097602", eur=8.4, name="DR. MARTENS FRILL SOCKS", color="Burgundy",
   sufs=[80,81,82,83],
   desc="Meias da Dr. Martens com babado de renda, em mistura de algodao organico e toque de segunda pele. Um detalhe de renda para os pes, feitas para combinar com as botas e sapatos da marca.",
   bul=["Mistura de algodao organico", "Babado de renda (lace frill)", "Produto 100% original Dr. Martens"]),
]

out = []
for it in itens:
    pr = preco(it["eur"])
    out.append({
        "name": it["name"], "brand": "Dr Martens", "marca_header": "DR. MARTENS", "secao": "DETALHES",
        "color": it["color"], "price_brl": pr,
        "images": gal(it["code"], it["sufs"]), "imagens_por_url": True,
        "descricao": it["desc"], "caimento_material": it["bul"],
        "seo_title": (it["name"].title().replace("Dr. Martens", "Dr. Martens") + " - " + it["color"])[:70],
        "seo_description": (it["desc"][:120] + " Original, importado, ate 12x na Stivali.")[:160],
        "tags": ["dr martens", "acessorios"],
        "sizes": ["\u00danico"], "category_id": CAT, "weight": 0.1, "stock": 2,
    })

json.dump(out, open("/home/claude/nuvemshop-stock-sync/dm_acessorios2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "anuncios | cat", CAT)
for p in out:
    print("  R$", int(p["price_brl"]), "|", len(p["images"]), "fotos |", p["color"], "|", p["name"])
