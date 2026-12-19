# -*- coding: utf-8 -*-
"""Bones (caps) -> bones_ssense.json (cat 39796862). Fonte SSENSE (en-es).
Formula EUR x 6.5 + 6477 (termina em 7). Preco=euro exibido. Titulo MARCA+nome EN.
Desc fiel PT 3a pessoa. Tamanho Unico. Marcas: VETEMENTS, VAQUERA, Acne Studios."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=39796862; ADD=6477
BASE="https://img.ssensemedia.com/images/"
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
def imgs(code,slug,n):
    return [f"{BASE}{code}_{i}/{slug}.jpg" for i in range(1,n+1)]
P=[
 {"brand":"VETEMENTS","name":"Black 'My Name' Sticker Cap","cor":"Black","corpt":"preto","eur":279,"code":"262669M139004","slug":"vetements-black-my-name-sticker-cap","nimg":3,
  "desc":"Bone de sarja de algodao da Vetements, com ilhoses bordados na copa, patch de logo emborrachado na frente, aba curva, texto bordado no fechamento de velcro e pala (browband) matelasse. Cor do fabricante: preto. Produzido na China."},
 {"brand":"VAQUERA","name":"Black Woven Baseball Cap","cor":"Black","corpt":"preto","eur":190,"code":"262999M139000","slug":"vaquera-black-woven-baseball-cap","nimg":3,
  "desc":"Bone de sarja de algodao da Vaquera, com ilhoses bordados na copa, logo, grafismo e texto bordados na frente, efeito destroyed na aba curva, fechamento com regulagem (cinch) e pala matelasse. Cor do fabricante: preto. Produzido na China."},
 {"brand":"Acne Studios","name":"Pink Logo Cap","cor":"Mauve Pink","corpt":"rosa mauve","eur":240,"code":"261129M139018","slug":"acne-studios-pink-logo-cap","nimg":3,
  "desc":"Bone de sarja de algodao da Acne Studios, com efeito de descoloracao por toda a peca, ilhoses bordados na copa, logo e texto bordados na aba curva, fechamento com regulagem (cinch) e pala de sarja matelasse. Cor do fabricante: rosa mauve. Produzido em Portugal."},
 {"brand":"VETEMENTS","name":"Black Cradle of Filth Edition Cap","cor":"Black","corpt":"preto","eur":255,"code":"262669M139012","slug":"vetements-black-cradle-of-filth-edition-cap","nimg":3,
  "desc":"Bone de sarja de algodao da Vetements, da colaboracao VETEMENTS x Cradle of Filth, com ilhoses bordados na copa, logo bordado na aba curva, grafismo estampado na parte interna da aba e texto bordado no fechamento de velcro. Cor do fabricante: preto. Produzido na China."},
 {"brand":"VETEMENTS","name":"Black Bottle-Opener Cap","cor":"Black","corpt":"preto","eur":257,"code":"262669M139011","slug":"vetements-black-bottle-opener-cap","nimg":3,
  "desc":"Bone de sarja de algodao da Vetements, com ilhoses bordados na copa, abridor de garrafa na aba curva, logo gravado na ferragem e logo bordado no fechamento de velcro. Cor do fabricante: preto. Produzido na China."},
]
out=[]
for p in P:
    nome=f"{p['brand']} {p['name']}".upper()
    preco=preco7(p["eur"])
    bullets=["Material: Sarja de algodao (cotton twill)","Tamanho unico (ajustavel)",f"Peca original {p['brand']}, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} {p['brand']}"[:70]
    seo_d=(f"Bone {p['brand']} {p['name']} ({p['corpt']}), original e importado. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":p["brand"],"marca_header":p["brand"].upper(),"secao":"CAIMENTO & MATERIAL",
      "images":imgs(p["code"],p["slug"],p["nimg"]),"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["bones","acessorios","masculino",p["brand"].lower(),p["cor"].lower()],
      "sizes":["\u00danico"],"category_id":CAT,"weight":0.4,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/bones_ssense.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
