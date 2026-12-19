# -*- coding: utf-8 -*-
"""ERD acessorios (cintos) -> erd_cintos.json (cat 42345055). Formula ERD acessorios:
USD -> EUR (x0.91) -> x6.5 + 4500, termina em 7. Titulo EN oficial, desc PT 3a pessoa.
Cintos: tamanho em cm mantido como numero."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=42345055; ADD=4500; USD_EUR=Decimal("0.91")
BASE="https://cdn.shopify.com/s/files/1/0729/7482/7794/files/"
def preco7(usd):
    b=Decimal(str(usd))*USD_EUR*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"name":"STAR OF DAVID TEXAS SERENADE BELT (HOLIDAY EXCLUSIVE)","cor":"Black","corpt":"preto","usd":2500,"sz":["85","90","100"],
  "mat":"Couro bovino pesado (heavy cowhide)",
  "imgs":["10-0761-A.png","10-0761-B.png"],
  "desc":"Cinto da Enfants Riches Deprimes em couro bovino pesado (heavy cowhide). Fivela, passador e ponteira em white bronze fundidos sob medida, com cravejado (studding) feito a mao por toda a peca e tachas exclusivas em formato de Estrela de David espinhada. Produzido nos EUA."},
 {"name":"SATORI BRAIDED BELT (HOLIDAY EXCLUSIVE)","cor":"Punch Red","corpt":"vermelho","usd":2450,"sz":["80"],
  "mat":"Couro de vitelo tingido (calfskin)",
  "imgs":["10-0759-A.png","10-0759-B.png"],
  "desc":"Cinto da Enfants Riches Deprimes em couro de vitelo tingido (calfskin). Fivela, passador e ponteira assinatura em white bronze, com padrao de trancado exclusivo e corrente metalica embutida. Produzido na Italia."},
]
out=[]
for p in P:
    nota="Tamanho em cm (comprimento do cinto): "+", ".join(p["sz"])
    nome=f"ENFANTS RICHES D\u00c9PRIM\u00c9S {p['name']} {p['cor']}".upper()
    preco=preco7(p["usd"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Enfants Riches Deprimes, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Enfants Riches Deprimes {p['cor']}"[:70]
    seo_d=(f"Cinto Enfants Riches Deprimes {p['name'].title()} na cor {p['corpt']}, original e importado. Em ate 12x. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Enfants Riches D\u00e9prim\u00e9s","marca_header":"ENFANTS RICHES D\u00c9PRIM\u00c9S","secao":"CAIMENTO & MATERIAL",
      "images":[BASE+f for f in p["imgs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["enfants riches deprimes","erd","acessorios","cintos",p["cor"].lower()],
      "sizes":p["sz"],"category_id":CAT,"weight":0.6,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/erd_cintos.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
