# -*- coding: utf-8 -*-
"""ERD calcas -> erd_calcas.json (cat 42346371). Formula ERD, numeracao mantida original
(cintura de jeans 29-36 e alfaiataria IT 50 ficam como estao). Titulo EN, desc PT 3a pessoa."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=42346371; ADD=4500; USD_EUR=Decimal("0.91")
BASE="https://cdn.shopify.com/s/files/1/0729/7482/7794/files/"
def preco7(usd):
    b=Decimal(str(usd))*USD_EUR*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"name":"PRISON TROUSERS (HOLIDAY EXCLUSIVE)","cor":"Black Blue Stripe","corpt":"listrado preto e azul","usd":3750,"sz":["50"],
  "mat":"Linho italiano listrado","imgs":["06-0440-A.png","06-0440-B.png"],
  "desc":"Calca de alfaiataria da Enfants Riches Deprimes em linho italiano listrado, com forro em sarja de viscose. Fechamento do cos com gancho e ilhos, pregas na frente, cos traseiro em 'V' rabo de peixe, bolso besom unico atras e barra com dobra (cuff). Produzida na Italia."},
 {"name":"REPAIR LEATHER FLARE JEANS (HOLIDAY EXCLUSIVE)","cor":"Dark Green","corpt":"verde escuro","usd":4370,"sz":["29","30","31"],
  "mat":"Couro de vitelo (veal leather)","imgs":["05-0572-A.png","05-0572-B.png"],
  "desc":"Calca flare cinco bolsos da Enfants Riches Deprimes em couro de vitelo (veal leather), com forro em sarja de viscose. Fechamento de botoes (button-fly), passantes no cos, costura de reparo (repair) feita a mao no joelho e na barra traseira e ferragens com a marca ERD. Produzida na Italia."},
 {"name":"CORDUROY PATCH SOSO TROUSERS","cor":"Black Charcoal","corpt":"preto carvao","usd":2050,"sz":["29","30","31","32","34","36"],
  "mat":"Veludo cotele de algodao japones","imgs":["06-0434-A.png","06-0434-B.png"],
  "desc":"Calca de trabalho de perna reta da Enfants Riches Deprimes em veludo cotele de algodao japones. Fechamento de botoes, bolsos embutidos na frente, bolsos besom duplos atras, patches de patchwork em contraste na frente, reparos aplicados, lavagem vintage assinatura e distressing por toda a peca. Produzida no Japao."},
]
out=[]
for p in P:
    nota="Numeracao original do site: "+", ".join(p["sz"])
    nome=f"ENFANTS RICHES D\u00c9PRIM\u00c9S {p['name']} {p['cor']}".upper()
    preco=preco7(p["usd"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Enfants Riches Deprimes, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Enfants Riches Deprimes {p['cor']}"[:70]
    seo_d=(f"Calca Enfants Riches Deprimes {p['name'].title()} na cor {p['corpt']}, original e importada. Em ate 12x. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Enfants Riches D\u00e9prim\u00e9s","marca_header":"ENFANTS RICHES D\u00c9PRIM\u00c9S","secao":"CAIMENTO & MATERIAL",
      "images":[BASE+f for f in p["imgs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["enfants riches deprimes","erd","calcas","masculino",p["cor"].lower()],
      "sizes":p["sz"],"category_id":CAT,"weight":1.0,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/erd_calcas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
