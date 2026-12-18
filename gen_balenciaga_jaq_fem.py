# -*- coding: utf-8 -*-
"""Jaquetas femininas Balenciaga -> balenciaga_jaquetas_femininas.json (cat 37386290).
EUR*6.5+5900 (termina em 7). Numerico EU->BR(-2) ; letras BR (XXS->2PP..XXL->2GG).
Titulo EN maiusc, desc PT 3a pessoa, todas as fotos."""
import json, re
from decimal import Decimal, ROUND_HALF_UP
CAT=37386290; ADD=5900
DAM="https://balenciaga.dam.kering.com/asset/{u}/eCom/{s}_{v}.jpg"
LET={"XXXS":"3PP","XXS":"2PP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","XXL":"2GG","XXXL":"3GG"}
def preco7(e):
    b=Decimal(str(e))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
def conv(sizes):
    if all(re.fullmatch(r"\d+",s) for s in sizes):
        br=[str(int(s)-2) for s in sizes]
        return br, f"Numeracao brasileira {', '.join(br)} (equivale ao europeu {', '.join(sizes)})"
    else:
        br=[LET.get(s,s) for s in sizes]
        return br, f"Numeracao em letras {', '.join(br)} (equivale ao padrao europeu {', '.join(sizes)})"
# sku, model EN, cor EN, cor PT, eur, sizes(EU/letras), mat PT, desc PT, [(uuid,view)...]
P=[
 {"sku":"A009RHTPQ381000","model":"Bodies Reversible Cropped Blouson","cor":"Black","corpt":"preto","eur":3500,
  "sz":["34","36","38","40","42"],"mat":"Textil (reversivel)",
  "desc":"Jaqueta cropped reversivel da colecao Ski da Balenciaga, na cor preto, com estampa Bodies. Peca tecnica e versatil, que une funcionalidade e estilo.",
  "imgs":[("86512a57-b200-43fe-92a6-e9714a6bbc89","F"),("","D2")],"views":["F","D","G","I","H","J","L"]},
 {"sku":"A00G1UTPO394100","model":"Round Puffer","cor":"Dark Navy","corpt":"azul-marinho escuro","eur":3200,
  "sz":["34","36","38","40","42"],"mat":"Nylon leve e fosco",
  "desc":"Jaqueta puffer de silhueta arredondada da Balenciaga, em nylon leve e fosco, na cor azul-marinho escuro.",
  "views":["F","G","I","H","J","L"]},
 {"sku":"A009FDTUS116400","model":"Round Bomber","cor":"Red","corpt":"vermelho","eur":4900,
  "sz":["34","36","38","40","42","44","46"],"mat":"Couro de cordeiro (lambskin)",
  "desc":"Jaqueta bomber de silhueta arredondada da Balenciaga, em couro de cordeiro (lambskin) macio e leve, na cor vermelho, com gola alta escultural, ombros caidos e martingale ajustavel nas costas (look 74 da colecao Inverno 26).",
  "views":["F","G","J","L"]},
 {"sku":"A009FZTUS111000","model":"Wrap Collar Blouson","cor":"Black","corpt":"preto","eur":6900,
  "sz":["32","34","36","38","40","42","44","46"],"mat":"Couro de cordeiro (lambskin)",
  "desc":"Jaqueta (blouson) com gola envolvente da Balenciaga, em couro de cordeiro (lambskin) macio e leve, na cor preto.",
  "views":["F","G","J","L"]},
 {"sku":"A00IS8TVRB61240","model":"Rainbow Drop Relaxed Bow Jacket","cor":"Grey","corpt":"cinza","eur":9500,
  "sz":["S","M","L"],"mat":"Tafeta tecnico",
  "desc":"Jaqueta relaxada com laco da Balenciaga, em tafeta tecnico na cor cinza (look 41 da colecao Primavera 27).",
  "views":["F","G","I","H","J","L"]},
 {"sku":"A00IS7TVT461000","model":"Relax Bow Jacket","cor":"Black","corpt":"preto","eur":2900,
  "sz":["S","M","L"],"mat":"La tropical leve",
  "desc":"Jaqueta relaxada com laco da Balenciaga, em la tropical leve, na cor preto.",
  "views":["F","D"]},
 {"sku":"A00ISATVRC17048","model":"Double Breasted Palm Trees Embroidered Coat","cor":"Antique Gold","corpt":"dourado antigo","eur":15000,
  "sz":["S","M","L"],"mat":"Tafeta tecnico com palmeiras bordadas",
  "desc":"Casaco trespassado (double-breasted) da Balenciaga com palmeiras bordadas, em tafeta tecnico na cor dourado antigo (look 24 da colecao Primavera 27).",
  "views":["F","G","I","H","J","L"]},
 {"sku":"A00G1QTUP279710","model":"Tulip Trench Coat","cor":"Light Beige","corpt":"bege claro","eur":2900,
  "sz":["32","34","36","38","40","42","44","46"],"mat":"Sarja de algodao",
  "desc":"Trench coat Tulip da Balenciaga, em sarja de algodao na cor bege claro.",
  "views":["F","G","I","H","J","L"]},
 {"sku":"A009LVTVU071070","model":"Long Cocoon Coat","cor":"Black White","corpt":"preto e branco","eur":5900,
  "sz":["32","34","36","38","40","42","44","46"],"mat":"Tweed espinha de peixe (la)",
  "desc":"Casaco longo cocoon da Balenciaga, em tweed espinha de peixe (herringbone) na cor preto e branco (look 36 da colecao Inverno 26).",
  "views":["F","G","I","H","J","L"]},
 {"sku":"A00G1TTVQ122135","model":"Bomber","cor":"Brown","corpt":"marrom","eur":4500,
  "sz":["XXS","XS","S","M","L","XL","XXL"],"mat":"Textil pelucia (plush)",
  "desc":"Jaqueta bomber da Balenciaga, em textil pelucia (plush) na cor marrom.",
  "views":["F","G","I","H","J","L"]},
 {"sku":"A00GP5TUM201000","model":"Shirt Dress","cor":"Black","corpt":"preto","eur":4500,
  "sz":["32","34","36","38","40","42","44","46"],"mat":"Popeline de algodao",
  "desc":"Vestido camisa da Balenciaga, em popeline de algodao na cor preto (look 73 da colecao Primavera 27).",
  "views":["F","G","I","H","J","L"],"tipo":"vestido"},
]
# UUIDs completos por produto (view->uuid) coletados
U={
"A009RHTPQ381000":{"F":"86512a57-b200-43fe-92a6-e9714a6bbc89","D":"1b65aeb0-9824-432e-bdf0-e887fc9d793a","G":"849abd51-b423-4d65-978c-2cf82e94dccb","I":"71a6e604-80f0-443b-98e7-7fa90b5ef497","H":"401bc879-19a9-4db0-a638-af26d99e6290","J":"b1edd099-01ce-4cf0-b403-ed77b3d29221","L":"926671d9-ff2e-43ac-93fe-6abaf9b88a84"},
"A00G1UTPO394100":{"F":"01e2ee4a-0682-4d06-ac41-d03c735da422","G":"d5dfc80c-3ad2-4bfe-a222-65d7e7240691","I":"ca856198-e8c0-484e-9cca-23373f93df7d","H":"37115a78-2fda-42a8-86c3-43e20923cd60","J":"cfbc098c-c80f-439f-9c6f-1f9c8936e483","L":"96970782-1202-461d-9193-bcbb2799e7e4"},
"A009FDTUS116400":{"F":"d18c212d-9e93-48c3-b0a2-eeeda17d93fe","G":"04148a37-dff7-4885-b817-1030e3739dbd","J":"417e2564-823d-44db-af79-c4a1e624bcc2","L":"f55ba563-7f1e-44a8-b278-99a3514d8292"},
"A009FZTUS111000":{"F":"62a2dd07-e582-45c2-ae38-73e542cae434","G":"a7791aba-0ee7-47ae-b939-187c3e354878","J":"5aaec239-5392-42a9-b76d-c66a04ddd06f","L":"3203a9e2-1596-4999-b912-90172d50b216"},
"A00IS8TVRB61240":{"F":"004a5cd8-af7d-4973-84f9-8d98c8d28248","G":"5453098b-c91c-45f5-9686-b924f5501155","I":"218541f8-4ea7-40a0-a613-411963e03b54","H":"863810b4-b3e1-4b1b-ab12-7237192287da","J":"450077a0-2ad9-4d4a-b958-727b0a98a423","L":"1ee7bfdf-a0fa-4837-bd4a-95928a3c8557"},
"A00IS7TVT461000":{"F":"44e78843-c0b5-41a8-9903-5099cb6706ea","D":"d8c83c7e-8c89-45c9-a239-7d21e5212363"},
"A00ISATVRC17048":{"F":"f035bea3-5607-400c-a079-6b4d35232151","G":"1a8de5b7-1032-4185-8cce-086e2e987587","I":"b258defa-5c99-4a32-8723-815486d1e8f6","H":"27ee5d3d-46f0-43c9-8b50-10ca97fac0bb","J":"e3a4314b-0f4e-41ea-bd61-3ad82a2c1d93","L":"553cc5fb-55ce-4d82-b90a-3f7dde120609"},
"A00G1QTUP279710":{"F":"e3def66e-86ec-4d1f-9630-e49c248bb613","G":"e26c2c93-bcab-4249-822c-20da34af2e94","I":"2ca10909-dcc5-43f5-a1fd-086f962f0ac2","H":"dc0055af-3913-415a-bfcf-fba0d36b8f8e","J":"eb9a20bc-44ca-4d4b-8a4f-d595aa2c39ef","L":"f2303164-8624-4cd7-a01e-0920bef45591"},
"A009LVTVU071070":{"F":"13e4f165-84bf-44dd-aebb-1fd99c655112","G":"47e41685-6a4e-4e56-9a56-58fc4973ce5e","I":"23a3e5d1-dc46-40f3-99bd-281f5cd05154","H":"d26496e3-a0ad-4a0a-bb72-74ded8b21bff","J":"efd0f347-6b6c-4371-a3d4-49ea5197b315","L":"6622839b-c486-43c4-9cbc-847d171aab8d"},
"A00G1TTVQ122135":{"F":"0649cfc8-306d-4516-948c-288ad5e1bb69","G":"0ed68dda-e93b-4e4c-9f05-ed4e35536af7","I":"0c0ae8bd-b5d0-4ac2-a06f-1c598c4a18d3","H":"c137cad2-1d3a-4aff-80a9-67a7c995a5c4","J":"7ba06c34-84a9-47b6-b47e-4064d046cc1f","L":"0b4cfa74-fe68-413b-b0cc-258ed526b8fa"},
"A00GP5TUM201000":{"F":"1f933903-3a8b-4ca7-b83e-ce12159b1ed8","G":"d0b8fad7-a199-4fe6-af69-eb0684c21225","I":"e097319e-3447-4e55-8a32-0230e20e3911","H":"efc0980d-81d6-4c14-a628-f001043ca332","J":"00f93d4b-0ea4-41a1-b61e-bcaa78679b9f","L":"40a54f09-88e8-4a8d-9579-671c36ce7c29"},
}
# P1 so tinha F coletado garantido; usa apenas as views com uuid conhecido
out=[]
for p in P:
    sku=p["sku"]; um=U.get(sku,{})
    imgs=[DAM.format(u=um[v],s=sku,v=v) for v in p["views"] if v in um]
    br,nota=conv(p["sz"])
    nome=f"BALENCIAGA {p['model']} {p['cor']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", f"Modelo: {p['model']}", nota, "Peca original Balenciaga, importada \u00b7 pronta entrega"]
    tipo=p.get("tipo","jaqueta")
    seo_t=f"{'Vestido' if tipo=='vestido' else 'Jaqueta'} Balenciaga {p['model']} {p['cor']}"[:70]
    seo_d=(f"{'Vestido' if tipo=='vestido' else 'Jaqueta feminina'} Balenciaga {p['model']} na cor {p['corpt']}, original e importad{'o' if tipo=='vestido' else 'a'}. Em ate 12x no cartao, frete para todo o Brasil. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"Balenciaga","marca_header":"BALENCIAGA","secao":"CAIMENTO & MATERIAL",
      "images":imgs,"color":p["cor"],"price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["balenciaga","jaquetas","feminino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.2,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/balenciaga_jaquetas_femininas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
