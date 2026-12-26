# -*- coding: utf-8 -*-
"""Bolsas Balenciaga (Rodeo Ultralight) -> balenciaga_bolsas.json (cat 37386401).
EUR*6.5+5900 (termina em 7). Tamanho Unico. Titulo EN, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37386401; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{c}_{v}.jpg"
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"code":"A00GNE2ACZG1021","model":"Rodeo Ultralight Handbag Large","cor":"Black Brown","corpt":"preto e marrom","eur":3800,
  "desc":"Bolsa de mao Rodeo Ultralight (grande) da Balenciaga, em couro de cordeiro ultraleve (lambskin) na cor preto, com forro de nylon marrom e ferragens em prata envelhecida.",
  "pr":[("F","8c62e8db-9949-402f-9741-b2a0036695e1"),("J","ec40a296-ed91-4040-8b7f-b91b2bdcda06"),("D","a421fdef-c553-42ce-b661-80ba6e4b1bfe"),("A","0d939503-8d9f-441f-8853-a632ab2ff43b"),("E","d8abe564-8100-46e8-b533-0c5f52d0299c")]},
 {"code":"A00GNE2ACZG3597","model":"Rodeo Ultralight Handbag Large","cor":"Khaki Stone Beige","corpt":"caqui e bege pedra","eur":3800,
  "desc":"Bolsa de mao Rodeo Ultralight (grande) da Balenciaga, em couro de cordeiro ultraleve (lambskin) na cor caqui, com forro de nylon bege pedra e ferragens em prata envelhecida.",
  "pr":[("F","c40a2679-a452-40df-92bd-2b4e7e60f7f3"),("J","f04079a1-04db-4129-af97-ddb082674962"),("D","7db7b73d-66fd-4014-8e0e-4bf18ddadf30"),("A","8ef41468-4034-44fa-9789-3314deb6952e"),("E","499395fe-bce0-4720-bda4-8f106cc9b023"),("L","23b74669-b99c-4232-b919-ed8ab8b4bc6f"),("G","b964cc6f-011a-49a5-bcd0-d85c9156280f"),("H","8b683252-1ca7-4a4d-8f84-3698cbc1fb79"),("B","46cb8216-9cc5-4bc2-884d-c66f735a85fa")]},
 {"code":"A00GNE2ACZG7097","model":"Rodeo Ultralight Handbag Large","cor":"Lemonade Stone Beige","corpt":"limonada e bege pedra","eur":3800,
  "desc":"Bolsa de mao Rodeo Ultralight (grande) da Balenciaga, em couro de cordeiro ultraleve (lambskin) na cor limonada, com forro de nylon bege pedra e ferragens em prata envelhecida.",
  "pr":[("F","cd69ada9-74ce-41e8-b9f5-58f2163aede6"),("J","bc9bb0b0-028b-4663-958f-992bec27efc0"),("D","e154c799-07f5-4e20-bb2c-71c45c9cbfc8"),("A","42574e8b-364a-4c26-a6d4-213f6b1315b3"),("E","5d8abfa6-30fb-46fa-af6b-69064d085048"),("L","0d9a05a2-03d4-4cfa-ad9b-695efdfcecfc"),("G","74ab6e1d-baac-4545-a637-c46dd90919c9"),("H","30599553-0949-43af-95df-795c2408a269"),("B","94d1b8f2-ae90-4c0a-b9bb-f09e973e2fd4")]},
 {"code":"A00GNP2ACZG6355","model":"Rodeo Ultralight Handbag Medium","cor":"Ruby Pink","corpt":"rubi e rosa","eur":3200,
  "desc":"Bolsa de mao Rodeo Ultralight (media) da Balenciaga, em couro de cordeiro ultraleve (lambskin) na cor rubi, com forro de nylon rosa e ferragens em prata envelhecida (look 24 da colecao Primavera 27).",
  "pr":[("F","31af643b-4ee8-409a-8d65-4d24f83ced07"),("J","1d6fc13b-1d2f-45f2-997e-3a7a55bce4c4"),("D","35faeb68-f9e8-4e7b-b315-b24f0b7fe5a4"),("A","31be1f46-23ac-45db-8cc6-eef0c8b9551b"),("E","f31a78b1-84f2-4575-bdec-6ee865e85351"),("L","cd3cf829-0df0-49db-8253-895f46bd9fb6"),("G","30fb7d41-6791-40f8-991d-d1cab2ea3099"),("H","aabc8251-59b8-44c1-9141-1737c1275646"),("B","ba432891-0f37-4c3c-be7e-e0a0eae3ee89")]},
]
out=[]
for p in P:
    nome=f"BALENCIAGA {p['model']} {p['cor']}".upper()
    preco=preco7(p["eur"])
    bullets=["Material: Couro de cordeiro ultraleve (lambskin)", f"Modelo: {p['model']}",
             "Ferragens em prata envelhecida", "Forro de nylon", "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Bolsa Balenciaga {p['model']} {p['cor']}"[:70]
    seo_d=(f"Bolsa Balenciaga {p['model']} na cor {p['corpt']}, couro original importado. Em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"DETALHES",
      "images":[DAM.format(u=u,c=p["code"],v=v) for (v,u) in p["pr"]],"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","bolsas","feminino",p["cor"].lower()],
      "sizes":["\u00danico"],"category_id":CAT,"weight":0.9,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_bolsas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
