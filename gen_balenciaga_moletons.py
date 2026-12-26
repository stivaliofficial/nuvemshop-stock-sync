# -*- coding: utf-8 -*-
"""Moletons Balenciaga -> balenciaga_moletons.json (cat 37386085).
EUR*6.5+5900 (termina em 7). Letras BR: XXXS->3PP, XXS->2PP, XS->PP, S->P, M->M, L->G, XL->GG, XXL->2GG.
Titulo EN maiusc, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37386085; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
LET={"XXXS":"3PP","XXS":"2PP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"sku":"850338TVVS91077","model":"New Hope Oversized Zip-up Hoodie","cor_en":"Black Green","cor_pt":"preto e verde","eur":1200,
  "letras":["XS","S","M","L","XL"],"mat":"Moletom dry fleece (felpa seca)",
  "desc":"Moletom (hoodie) com capuz e ziper da Balenciaga, de modelagem oversized, na cor preto e verde, em moletom dry fleece, com estampa New Hope.",
  "fit":"Modelagem oversized","imgs":[("0279b933-db8e-44a6-a073-eb660c5c45d8","F"),("b8b7bcf4-03ce-48bc-8696-7f5a79365370","D")]},
 {"sku":"A009EATVVE31000","model":"Silver Tape Balenciaga Back Large Zip-up Hoodie","cor_en":"Black","cor_pt":"preto","eur":1300,
  "letras":["XXXS","XXS","XS","S","M","L","XL","XXL"],"mat":"Moletom dry fleece (felpa seca)",
  "desc":"Moletom (hoodie) com capuz e ziper da Balenciaga, de ajuste amplo (large fit), na cor preto, em moletom dry fleece, com fita prateada (silver tape) e logo Balenciaga nas costas.",
  "fit":"Ajuste amplo (large fit)","imgs":[("06429cae-b7fc-4da6-9dee-5423aefc6d18","F"),("7a47212c-b6f6-42cd-ab02-0040909e0903","G"),("76b6eeb2-51db-4bdf-8ad4-5d52b918b2ec","J"),("d49783fb-31bb-47c1-8935-1c74051d9996","L")]},
 {"sku":"767877TSVR11083","model":"Automobili Lamborghini Hoodie Medium Fit","cor_en":"Faded Black","cor_pt":"preto desbotado","eur":950,
  "letras":["XXS","XS","S","M","L","XL","XXL"],"mat":"Moletom dry fleece (felpa seca)",
  "desc":"Moletom (hoodie) com capuz da Balenciaga, da colaboracao com a Automobili Lamborghini, de modelagem medium fit, na cor preto desbotado, em moletom dry fleece.",
  "fit":"Modelagem medium fit","imgs":[("43e72218-9df0-4b79-8789-6766aa3fe2d6","F"),("cee83845-a865-47fe-8183-868db0f95a88","D")]},
]
out=[]
for p in P:
    br=[LET[x] for x in p["letras"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao europeu {', '.join(p['letras'])})"
    nome=f"BALENCIAGA {p['model']} {p['cor_en']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['model']}", nota, p["fit"], "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Moletom Balenciaga {p['model']} {p['cor_en']}"[:70]
    seo_d=(f"Moletom Balenciaga {p['model']} na cor {p['cor_pt']}, original e importado. Em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":[DAM.format(u=u,s=p["sku"],v=v) for (u,v) in p["imgs"]],"color":p["cor_en"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","moletom","masculino",p["cor_en"].lower()],
      "sizes":br,"category_id":CAT,"weight":0.8,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_moletons.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
