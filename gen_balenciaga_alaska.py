# -*- coding: utf-8 -*-
"""2 botas extra Alaska Fur -> balenciaga_botas_alaska.json (categoria 37386060). Mesma formula."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=37386060; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
P=[
 {"sku":"802205WBFC12200","model":"Alaska Fur High Boot","cor_en":"Brown","cor_pt":"marrom","eur":1590,
  "eu":[39,40,41,42,43,44,45],"mat":"Couro de bezerro (split calfskin) e material sintetico",
  "desc":"Bota alta Alaska Fur da Balenciaga, em couro de bezerro (split calfskin) na cor marrom com detalhes em pelo sintetico branco. Modelo de cano alto, encorpado e aquecido, com atitude utilitaria. Fabricada na Italia.",
  "imgs":[("3ead32f4-501a-478d-80ea-8391716adb0d","F"),("1de18e88-fcae-4186-9ccf-48d231254481","J"),("d07ff0a5-1b21-4a36-8808-f39134500947","I"),("ff509731-a08c-4879-8adc-7f1e91762c8b","L"),("58346ce8-ea3c-473c-83c9-a701832ef842","D"),("569afa09-a123-415b-a989-f59550a74f8d","E"),("f52e5843-a371-4690-aa37-56d20dd8afc5","A")]},
 {"sku":"802205WBFC14922","model":"Alaska Fur High Boot","cor_en":"Ciel","cor_pt":"azul ceu","eur":1590,
  "eu":[39,40,41,42,43,44,45,46],"mat":"Couro de bezerro (split calfskin) e material sintetico",
  "desc":"Bota alta Alaska Fur da Balenciaga, em couro de bezerro (split calfskin) na cor azul ceu com material sintetico. Modelo de cano alto, encorpado e aquecido, com atitude utilitaria. Fabricada na Italia.",
  "imgs":[("98c87424-800e-49db-9a30-4fe295f7f392","F"),("87391dc0-8dc3-4424-b8ee-cb9e044061c1","J"),("5a8fdb63-cfe4-4e3c-83c8-b6207c05acc5","D"),("0498ce09-f83d-4fec-992d-66a428090a2c","E"),("b4e0b413-8a00-49c2-8f87-b65cec0bc799","A")]},
]
out=[]
for p in P:
    eu=[s for s in p["eu"] if 35<=s<=47]; br=[str(s-2) for s in eu]
    nota=f"Numeracao brasileira {', '.join(br)} (equivale ao europeu {', '.join(str(s) for s in eu)})"
    nome=f"BALENCIAGA {p['model']} {p['cor_en']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['model']}", nota, "Fabricada na Italia", "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    seo_t=f"Bota Balenciaga {p['model']} {p['cor_en']} Original"[:70]
    seo_d=(f"Bota alta Balenciaga {p['model']} na cor {p['cor_pt']}, couro original importado. Numeracao BR, em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":[DAM.format(u=u,s=p["sku"],v=v) for (u,v) in p["imgs"]],"color":p["cor_en"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","botas",p["model"].lower(),p["cor_en"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.4,"stock":1})
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_botas_alaska.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"| BR",x["sizes"],"|",len(x["images"]),"fotos")
