# -*- coding: utf-8 -*-
"""VETEMENTS calcas -> vetements_calcas.json (cat 39663823). Fonte SSENSE.
Formula EUR x 6.5 + 6477 (termina em 7), preco=euro exibido. So tamanhos em estoque.
Jeans: cintura US -> BR = US + 10. Cargo (letras): XS->PP, S->P, M->M."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=39663823; ADD=6477
BASE="https://img.ssensemedia.com/images/"
LET={"XXS":"PPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG"}
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
def imgs(code,slug,n):
    return [f"{BASE}{code}_{i}/{slug}.jpg" for i in range(1,n+1)]
# jeans: lista de cinturas US disponiveis -> BR = US+10
P=[
 {"name":"Blue Back-To-Front Hip-Hop Jeans","cor":"Blue","corpt":"azul medio vintage","eur":379,"code":"261669M186002","slug":"vetements-blue-back-to-front-hip-hop-jeans","nimg":4,"tipo":"jeans","us":[30],
  "mat":"Denim 100% algodao (sem elastano)",
  "desc":"Calca jeans (denim sem elastano) da Vetements, com construcao 'front-to-back' (frente e costas invertidas), desbotes e leve efeito destroyed por toda a peca, passantes de cinto, seis bolsos, braguilha com ziper, patch de logo em couro na frente do cos, bolsos chapados e patch de logo na lateral externa, presilha de martelo (hammer loop) na lateral e ferragens bronze gravadas com logo. Cor do fabricante: azul medio vintage. Produzida na Italia."},
 {"name":"Khaki Merged Cargo Pants","cor":"Khaki","corpt":"verde camuflado","eur":1431,"code":"262669M188002","slug":"vetements-khaki-merged-cargo-pants","nimg":3,"tipo":"letra","letras":["XS","S","M"],
  "mat":"Sarja de algodao (cotton twill)",
  "desc":"Calca cargo de sarja de algodao da Vetements, com padrao camuflado estampado por toda a peca, passantes de cinto, quatro bolsos, braguilha com ziper, tiras de ajuste (cinch) no cos e nas barras, bolsos cargo nas pernas e logo bordado na perna. Cor do fabricante: verde camuflado. Produzida na Italia."},
 {"name":"Blue Graffiti O-Leg Jeans","cor":"Blue","corpt":"azul (dirty blue)","eur":743,"code":"262669M186004","slug":"vetements-blue-graffiti-o-leg-jeans","nimg":3,"tipo":"jeans","us":[28,29,30,31,32],
  "mat":"Denim sem elastano",
  "desc":"Calca jeans (denim sem elastano) da Vetements, com desbotes, whiskering e manchas por toda a peca, passantes de cinto, cinco bolsos, braguilha com ziper, padrao grafico estampado na lateral externa e patch de logo no cos traseiro. Cor do fabricante: azul 'dirty blue'. Produzida na Italia."},
 {"name":"Blue Graffiti Baggy Jeans","cor":"Blue","corpt":"azul vintage","eur":893,"code":"262669M186009","slug":"vetements-blue-graffiti-baggy-jeans","nimg":3,"tipo":"jeans","us":[28,29,30,31,32,34],
  "mat":"Denim sem elastano",
  "desc":"Calca jeans (denim sem elastano) da Vetements, modelagem baggy, com desbotes por toda a peca, passantes de cinto, cinco bolsos, braguilha com ziper, grafismo estampado nas laterais externas e no yoke traseiro e patch de logo no cos traseiro. Cor do fabricante: azul vintage. Produzida na Italia."},
]
out=[]
for p in P:
    if p["tipo"]=="jeans":
        sizes=[str(u+10) for u in p["us"]]
        nota="Numeracao BR convertida da cintura US (US+10): "+", ".join(f"US{u}->{u+10}" for u in p["us"])
    else:
        sizes=[LET.get(x,x) for x in p["letras"]]
        nota=f"Numeracao em letras {', '.join(sizes)} (equivale a {', '.join(p['letras'])})"
    nome=f"VETEMENTS {p['name']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Vetements, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Vetements"[:70]
    seo_d=(f"Calca Vetements {p['name']} ({p['corpt']}), original e importada. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"VETEMENTS","marca_header":"VETEMENTS","secao":"CAIMENTO & MATERIAL",
      "images":imgs(p["code"],p["slug"],p["nimg"]),"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["vetements","calcas","masculino",p["cor"].lower()],
      "sizes":sizes,"category_id":CAT,"weight":1.0,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/vetements_calcas.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
