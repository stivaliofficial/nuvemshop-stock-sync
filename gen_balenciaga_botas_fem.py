# -*- coding: utf-8 -*-
"""Botas femininas Balenciaga -> balenciaga_botas_femininas.json (cat 37386239).
EUR*6.5+5900 (termina em 7). Calcado: BR=EU-2. Titulo EN, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37386239; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"sku":"A006L4WCIL11081","model":"Motor Over-the-knee Boot","cor":"Black","corpt":"preto","eur":1990,
  "eu":[35,36,37,38,39,40,41,42],"mat":"Couro de bezerro (calfskin)",
  "desc":"Bota feminina acima do joelho (over-the-knee) Motor da Balenciaga, em couro de bezerro (calfskin) na cor preto (look da colecao Inverno 26).",
  "pairs":[("F","24ce1960-c2ae-4842-8f8e-39f5a27f71f6"),("J","04001660-fc51-491b-95e7-9986cb76dadc"),("D","3d45703b-8b26-488a-868a-01b2fed55562"),("E","e6e4c2b2-f82c-45af-9f79-511df8b7be1f"),("A","93a6624f-b2a7-4377-8424-d8d161ddfaac")]},
 {"sku":"A00E6ZWCH622120","model":"Sierra Boot","cor":"Tan","corpt":"tostado","eur":1700,
  "eu":[35,36,37,38,39,40,41],"mat":"Couro de bezerro encerado (split calfskin)",
  "desc":"Bota feminina Sierra da Balenciaga, em couro de bezerro encerado (split calfskin) na cor tostado (tan).",
  "pairs":[("F","f33b97b3-b817-4f2d-a6b4-e877696a768d"),("J","d9fca28b-56fc-4b3a-bbd8-f2b7665e0c02"),("L","e2f91336-2698-4a0a-a374-ceaa4350668e"),("D","d7e8b11e-b5af-4f39-9e18-df4245b9943a"),("A","6591dc6f-7051-4c03-b7fd-c63f9ef21f83"),("G","a2d1cf00-a65c-4cd8-9450-4ebc2ce3e756"),("H","92f5d2da-ec3f-4bd7-98c7-ac71578203d4")]},
]
out=[]
for p in P:
    br=[str(s-2) for s in p["eu"]]
    nota=f"Numeracao brasileira {', '.join(br)} (equivale ao europeu {', '.join(str(s) for s in p['eu'])})"
    nome=f"BALENCIAGA {p['model']} {p['cor']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['model']}", nota, "Fabricada na Italia", "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Bota Balenciaga {p['model']} {p['cor']} Feminina"[:70]
    seo_d=(f"Bota feminina Balenciaga {p['model']} na cor {p['corpt']}, couro original importado. Numeracao BR, em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":[DAM.format(u=u,s=p["sku"],v=v) for (v,u) in p["pairs"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","botas","feminino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.4,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_botas_femininas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"| BR",x["sizes"],"|",len(x["images"]),"fotos")
