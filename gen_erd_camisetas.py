# -*- coding: utf-8 -*-
"""ERD camisetas -> erd_camisetas.json (cat 42346283). Formula ERD, letras S->P etc.
Titulo EN oficial (nome do JSON-LD, nao do handle), desc PT 3a pessoa."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=42346283; ADD=4500; USD_EUR=Decimal("0.91")
BASE="https://cdn.shopify.com/s/files/1/0729/7482/7794/files/"
LET={"XXS":"PPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG","XXL":"2GG","3XL":"3GG","XXXL":"3GG"}
def preco7(usd):
    b=Decimal(str(usd))*USD_EUR*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"name":"PORTRAIT OF YOUR FAMILY T-SHIRT (HOLIDAY EXCLUSIVE)","cor":"Worn Black","corpt":"preto desgastado","usd":1090,"sz":["S","M","L","XL"],
  "mat":"Malha de algodao leve com textura vintage","imgs":["01-1123-A.png","01-1123-B.png"],
  "desc":"Camiseta de manga curta da Enfants Riches Deprimes em malha de algodao leve com textura vintage. Modelagem boxy oversized, gola canelada, bainha com costura simples nos punhos e na barra, artwork estampado na frente e nas costas, lavagem vintage assinatura e distressing por toda a peca. Produzida nos EUA."},
 {"name":"SODOMA ASSEMBLAGE LS T-SHIRT (HOLIDAY EXCLUSIVE)","cor":"Sun Faded Black","corpt":"preto desbotado pelo sol","usd":1410,"sz":["S","M","L","2XL"],
  "mat":"Malha de algodao pesado","imgs":["SODO-A.png","SODO-B.png"],
  "desc":"Camiseta de manga longa da Enfants Riches Deprimes em malha de algodao pesado. Modelagem boxy, gola e punhos canelados, bainha com costura simples na barra, artwork estampado na frente e nas costas e patches estampados nas costas e nas mangas, com lavagem vintage assinatura. Produzida nos EUA."},
]
out=[]
for p in P:
    br=[LET.get(s,s) for s in p["sz"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao {', '.join(p['sz'])})"
    nome=f"ENFANTS RICHES D\u00c9PRIM\u00c9S {p['name']} {p['cor']}".upper()
    preco=preco7(p["usd"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Enfants Riches Deprimes, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Enfants Riches Deprimes {p['cor']}"[:70]
    seo_d=(f"Camiseta Enfants Riches Deprimes {p['name'].title()} na cor {p['corpt']}, original e importada. Em ate 12x. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Enfants Riches D\u00e9prim\u00e9s","marca_header":"ENFANTS RICHES D\u00c9PRIM\u00c9S","secao":"CAIMENTO & MATERIAL",
      "images":[BASE+f for f in p["imgs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["enfants riches deprimes","erd","camisetas","masculino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":0.4,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/erd_camisetas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
