# -*- coding: utf-8 -*-
"""Jaquetas Balenciaga -> balenciaga_jaquetas.json (cat 37385986). Mesma formula.
EUR*6.5+5900 (termina em 7). Letras BR (XXXS->3PP..XXL->2GG). Titulo EN, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37385986; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
LET={"XXXS":"3PP","XXS":"2PP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"sku":"A00JKWTSS131000","model":"Automobili Lamborghini Biker Jacket","cor_en":"Black","cor_pt":"preto","eur":7500,
  "letras":["XS","S","M","L","XL","XXL"],"mat":"Couro bullskin",
  "desc":"Jaqueta biker da Balenciaga, da colaboracao com a Automobili Lamborghini, em couro bullskin na cor preto, de toque macio e acabamento fosco.",
  "imgs":[("de2f6645-78bb-418d-a3b2-23438499278a","F"),("a9699c1c-f04b-4d07-a64d-73cc7239a075","D")]},
 {"sku":"839108TUQ111000","model":"Automobili Lamborghini Tracksuit Jacket","cor_en":"Black","cor_pt":"preto","eur":2100,
  "letras":["XS","S","M","L","XL","XXL"],"mat":"Popeline de algodao tecnico",
  "desc":"Jaqueta esportiva (tracksuit) da Balenciaga, da colaboracao com a Automobili Lamborghini, em popeline de algodao tecnico na cor preto.",
  "imgs":[("4be87798-9e23-4f86-a996-82a9c37572a2","F"),("0058789f-38a0-4e6b-b80c-3a36ed65ee2b","D")]},
 {"sku":"A00F02TUS372150","model":"Tracktop","cor_en":"Dark Brown White","cor_pt":"marrom escuro e branco","eur":3900,
  "letras":["XS","S","M","L","XL","XXL"],"mat":"Couro de cordeiro (lambskin)",
  "desc":"Jaqueta tracktop da Balenciaga em couro de cordeiro (lambskin) leve e acetinado, na cor marrom escuro e branco.",
  "imgs":[("a1ea52ff-5bb4-4225-8ec9-b50b86a6100a","F"),("320dfc82-9641-4078-b931-9a901268bbca","G"),("27acb464-fad0-4919-b395-5720b6fd3ca8","I"),("59f26c67-330c-4229-b4bd-a48bba768017","H"),("b59e116b-7b0a-4ad0-bf41-d0c840b7721d","J"),("edd4c707-8409-4de0-8483-577e9767f973","L")]},
]
out=[]
for p in P:
    br=[LET[x] for x in p["letras"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao europeu {', '.join(p['letras'])})"
    nome=f"BALENCIAGA {p['model']} {p['cor_en']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['model']}", nota, "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Jaqueta Balenciaga {p['model']} {p['cor_en']}"[:70]
    seo_d=(f"Jaqueta Balenciaga {p['model']} na cor {p['cor_pt']}, original e importada. Em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":[DAM.format(u=u,s=p["sku"],v=v) for (u,v) in p["imgs"]],"color":p["cor_en"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","jaquetas","masculino",p["cor_en"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.2,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_jaquetas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
