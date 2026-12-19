# -*- coding: utf-8 -*-
"""ERD moletons -> erd_moletons.json (cat 42346284). Formula ERD, letras S->P etc.
Titulo EN oficial, desc PT 3a pessoa. Fecha a marca ERD."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=42346284; ADD=4500; USD_EUR=Decimal("0.91")
BASE="https://cdn.shopify.com/s/files/1/0729/7482/7794/files/"
LET={"XXS":"PPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG","XXL":"2GG","3XL":"3GG","XXXL":"3GG"}
def preco7(usd):
    b=Decimal(str(usd))*USD_EUR*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
DESC="Moletom com capuz e ziper de manga longa da Enfants Riches Deprimes em moletinho frances escovado pesado (heavy brushed French terry). Modelagem boxy com ombro caido, corpo e capuz forrados em termico de algodao tonal, bolso canguru, punhos e cos canelados, artwork estampado no peito e ferragens com monograma da marca, com lavagem vintage."
P=[
 {"name":"THRASHED THERMAL LINED ZIP HOODIE","cor":"Washed Blue","corpt":"azul lavado","usd":2250,"sz":["S","M","L","XL","2XL"],"imgs":["02-0647-A.png","02-0647-B.png"]},
 {"name":"THRASHED THERMAL LINED ZIP HOODIE","cor":"Washed Black","corpt":"preto lavado","usd":2250,"sz":["S","M","L","XL","2XL"],"imgs":["02-0648-A.png","02-0648-B.png"]},
]
out=[]
for p in P:
    br=[LET.get(s,s) for s in p["sz"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao {', '.join(p['sz'])})"
    nome=f"ENFANTS RICHES D\u00c9PRIM\u00c9S {p['name']} {p['cor']}".upper()
    preco=preco7(p["usd"])
    bullets=["Material: Moletinho frances escovado pesado (heavy brushed French terry), forro termico de algodao", nota, "Peca original Enfants Riches Deprimes, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Enfants Riches Deprimes {p['cor']}"[:70]
    seo_d=(f"Moletom Enfants Riches Deprimes {p['name'].title()} na cor {p['corpt']}, original e importado. Em ate 12x. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Enfants Riches D\u00e9prim\u00e9s","marca_header":"ENFANTS RICHES D\u00c9PRIM\u00c9S","secao":"CAIMENTO & MATERIAL",
      "images":[BASE+f for f in p["imgs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":DESC,"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["enfants riches deprimes","erd","moletons","masculino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":0.9,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/erd_moletons.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
