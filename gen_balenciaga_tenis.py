# -*- coding: utf-8 -*-
"""Tenis masculino Balenciaga (Triple S.2) -> balenciaga_tenis_masculino.json (cat 37386034).
Mesma formula: EUR*6.5+5900 (termina em 7), BR=EU-2, titulo EN maiusc, desc PT 3a pessoa, todas as fotos."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37386034; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"sku":"865849WTSDH1980","model":"Damien Hirst Triple S.2 Sneaker","cor_en":"Black White","cor_pt":"preto e branco","eur":1050,
  "eu":[39,40,41,42,43,44,45,46,47],"mat":"Cabedal textil e sintetico",
  "desc":"Tenis Triple S.2 da colaboracao Balenciaga x Damien Hirst, criada em celebracao aos 25 anos da iconica bolsa Le City da Balenciaga. Silhueta Triple S.2 na cor preto e branco, com entressola robusta em camadas. Fabricado na Italia.",
  "imgs":[("418ccd9d-6dfa-4d7b-9333-49245150ba4e","F"),("77eac672-a102-4c32-b4cd-dd92c42ad823","J"),("eb1b5789-f594-4282-a928-7188b4cc6f21","L"),("3af491c9-9121-4d12-a0a1-aa03ad623c68","D"),("2c03af2f-e308-4c12-99a0-154330aecca0","E"),("8fbaec16-6763-4955-912c-cf54b5f54b9d","G"),("118ff28a-f9d9-4868-8b8b-20af10a227ef","H")]},
 {"sku":"865849WTR2G1800","model":"Triple S.2 Gradient Sneaker","cor_en":"Grey","cor_pt":"cinza","eur":875,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Poliuretano e poliester",
  "desc":"Tenis Triple S.2 na cor cinza com efeito gradiente, em poliuretano e poliester, com a entressola robusta em camadas caracteristica da linha Triple S. Fabricado na Italia.",
  "imgs":[("c1fdd35d-057e-4feb-a734-4c90729d5ed5","F"),("317bb6fe-ca00-4ebb-969c-79298dbebb54","J"),("d8969725-c9e8-4378-826c-b0687a8c1663","L"),("bc44f74b-1018-4e8d-90d3-c1e0cf4e0292","E"),("971bfc10-892c-497f-9049-e2f2a511c6d2","A"),("087a3412-ddae-4f2f-a844-d84a223a4d0e","G"),("d5a41d09-f5c7-4339-bec0-85e51fb33c7d","H")]},
 {"sku":"865849WTSDN4000","model":"Triple S.2 Denim Sneaker","cor_en":"Blue","cor_pt":"azul","eur":890,
  "eu":[39,40,41,42,43,44,45,46,47],"mat":"Algodao (efeito denim)",
  "desc":"Tenis Triple S.2 Denim em algodao na cor azul com efeito jeans, com a entressola robusta em camadas caracteristica da linha Triple S. Fabricado na Italia.",
  "imgs":[("e6216387-2bcb-4218-9298-1513e00f6d2c","F"),("5bcf03fd-fcea-42b6-a19f-c5c8482501e1","J"),("b6c28e18-8b4d-46d8-ac58-cfe8e39c0e5d","D"),("639f8b3d-5241-4df9-aaef-9d9ecc27329c","E"),("b0f038f2-da33-4f76-bc1b-a940e49d5a81","A"),("d5904265-2ef1-4e98-99e5-cd1c43c7adff","G"),("be230f5c-d6ba-44ec-bb98-208b6168c10d","H")]},
]
out=[]
for p in P:
    eu=[s for s in p["eu"] if 35<=s<=47]; br=[str(s-2) for s in eu]
    nota=f"Numeracao brasileira {', '.join(br)} (equivale ao europeu {', '.join(str(s) for s in eu)})"
    nome=f"BALENCIAGA {p['model']} {p['cor_en']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['model']}", nota, "Fabricado na Italia", "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Tenis Balenciaga {p['model']} {p['cor_en']}"[:70]
    seo_d=(f"Tenis Balenciaga {p['model']} na cor {p['cor_pt']}, original e importado. Numeracao BR, em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":[DAM.format(u=u,s=p["sku"],v=v) for (u,v) in p["imgs"]],"color":p["cor_en"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","tenis","masculino",p["model"].lower(),p["cor_en"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.3,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_tenis_masculino.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"| BR",x["sizes"],"|",len(x["images"]),"fotos")
