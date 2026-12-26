# -*- coding: utf-8 -*-
"""ERD jaquetas -> erd_jaquetas.json (cat 42361808). Formula ERD:
USD -> EUR (x0.91) -> x6.5 + 4500, termina em 7. Pular sold out.
Tamanhos S/M/L/XL/2XL -> P/M/G/GG/2GG (XS->PP). Titulo EN oficial, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=42361808; ADD=4500; USD_EUR=Decimal("0.91")
BASE="https://cdn.shopify.com/s/files/1/0729/7482/7794/files/"
LET={"XXS":"PPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG","XXL":"2GG","3XL":"3GG"}
def preco7(usd):
    eur=Decimal(str(usd))*USD_EUR
    b=eur*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"name":"ASSEMBLAGE WORK JACKET (HOLIDAY EXCLUSIVE)","cor":"Black","corpt":"preto","usd":3750,"sz":["M","L","XL"],
  "mat":"Lona de algodao americano 13oz","imgs":["HWJA.png","HWKB.png"],
  "desc":"Jaqueta de trabalho (work jacket) com ziper frontal da Enfants Riches Deprimes, em lona de algodao americano 13oz com forro de algodao espinha de peixe. Modelagem boxy, gola com detalhe em contraste, bolsos besom duplos no peito e na cintura, bolso interno, detalhe bi-swing nas costas e abas de ajuste com botao de pressao na cintura traseira."},
 {"name":"PERFECT AUSTRIAN JUNKIE JACKET (HOLIDAY EXCLUSIVE)","cor":"Black","corpt":"preto","usd":7860,"sz":["M"],
  "mat":"Couro de cordeiro (lambskin)","imgs":["03-0759-A.png","03-0759-B.png"],
  "desc":"Blazer de couro com botoes da Enfants Riches Deprimes, em couro de cordeiro (lambskin) com forro em sarja de viscose. Lapela entalhada, modelagem cropped, bolso no peito com fechamento de 3 botoes, casas de botao debruadas, detalhe de cinto nas costas com fivelas assinatura em formato de rosa nas laterais e bolsos besom duplos na cintura."},
 {"name":"ANTI - CHANCE DUCK HUNTING JACKET","cor":"Washed Black","corpt":"preto lavado","usd":3950,"sz":["S","M","L"],
  "mat":"Lona (canvas)","imgs":["03-0749-A.png","03-0749-B.png"],
  "desc":"Jaqueta de caca (hunting jacket) da Enfants Riches Deprimes, em lona (canvas) na cor preto lavado. Gola superior em veludo cotele, detalhe de cordao de couro e apito na casa de botao superior, bolsos chapados na frente, bolso besom com aba no peito esquerdo, bolsos de caca atras e reparos em patchwork com artwork estampado."},
]
out=[]
for p in P:
    br=[LET.get(s,s) for s in p["sz"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao {', '.join(p['sz'])})"
    nome=f"ENFANTS RICHES D\u00c9PRIM\u00c9S {p['name']} {p['cor']}".upper()
    preco=preco7(p["usd"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Enfants Riches Deprimes, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Enfants Riches Deprimes {p['cor']}"[:70]
    seo_d=(f"Jaqueta Enfants Riches Deprimes {p['name'].title()} na cor {p['corpt']}, original e importada. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Enfants Riches D\u00e9prim\u00e9s","marca_header":"ENFANTS RICHES D\u00c9PRIM\u00c9S","secao":"CAIMENTO & MATERIAL",
      "images":[BASE+f for f in p["imgs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["enfants riches deprimes","erd","jaquetas","masculino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.5,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/erd_jaquetas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
