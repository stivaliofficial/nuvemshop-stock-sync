# -*- coding: utf-8 -*-
"""VETEMENTS moletons -> vetements_moletons.json (cat 39690101). Fonte SSENSE (en-es).
Formula EUR x 6.5 + 6477 (termina em 7). Preco=euro exibido na pagina. Titulo VETEMENTS+nome EN.
Desc fiel PT 3a pessoa. Letras->BR. So tamanhos em estoque."""
import json
from decimal import Decimal, ROUND_HALF_UP
CAT=39690101; ADD=6477
BASE="https://img.ssensemedia.com/images/"
LET={"XXS":"PPP","XS":"PP","S":"P","M":"M","L":"G","XL":"GG","2XL":"2GG","XXL":"2GG"}
def preco7(eur):
    b=Decimal(str(eur))*Decimal("6.5")+Decimal(ADD)
    return int(((b-7)/10).quantize(Decimal("1"),ROUND_HALF_UP))*10+7
def imgs(code,slug,n):
    return [f"{BASE}{code}_{i}/{slug}.jpg" for i in range(1,n+1)]
P=[
 {"name":"Black Tape Logo Destroyed Hoodie","cor":"Faded Black","corpt":"preto desbotado","eur":693,"sz":["XS","S","L","XL"],"code":"262669M202031","slug":"vetements-black-tape-logo-destroyed-hoodie","nimg":4,
  "mat":"Moletom de algodao terry (atoalhado); acabamento 96% algodao, 4% elastano",
  "desc":"Moletom com capuz em algodao terry (atoalhado) da Vetements, com cordao no capuz, grafismo de logo no peito, bolso canguru 'mock' com bordas desfiadas (raw edge), efeito destroyed/distressing na barra e nos punhos canelados e logo bordado na parte de tras do capuz. Cor do fabricante: preto desbotado. Composicao: corpo 100% algodao, acabamento 96% algodao e 4% elastano. Produzido em Portugal."},
 {"name":"Black 'Explicit Language' Zip-Up Hoodie","cor":"Washed Black","corpt":"preto lavado","eur":687,"sz":["S","XL"],"code":"262669M202003","slug":"vetements-black-explicit-language-zip-up-hoodie","nimg":3,
  "mat":"Moletom de algodao terry (atoalhado)",
  "desc":"Moletom com capuz e ziper em algodao terry (atoalhado) da Vetements, com leve efeito destroyed por toda a peca, cordao e logo bordado no capuz, fechamento de ziper de duas vias, texto estampado no peito e no capuz, bolsos chapados na frente, barra e punhos canelados e ombros caidos. Cor do fabricante: preto lavado. Produzido em Portugal."},
 {"name":"Black Classic Logo Zip-Up Hoodie","cor":"Vintage Black","corpt":"preto vintage","eur":585,"sz":["XS","S","M","XL"],"code":"262669M202035","slug":"vetements-black-classic-logo-zip-up-hoodie","nimg":3,
  "mat":"Moletom de algodao terry (atoalhado)",
  "desc":"Moletom com capuz e ziper em algodao terry (atoalhado) da Vetements, com cordao e logo bordado no capuz, fechamento de ziper de duas vias, logo estampado no peito, bolsos chapados na frente, barra e punhos canelados e ombros caidos. Cor do fabricante: preto vintage. Produzido em Portugal."},
]
out=[]
for p in P:
    br=[LET.get(s,s) for s in p["sz"]]
    nota=f"Numeracao em letras {', '.join(br)} (equivale ao padrao internacional {', '.join(p['sz'])})"
    nome=f"VETEMENTS {p['name']}".upper()
    preco=preco7(p["eur"])
    bullets=[f"Material: {p['mat']}", nota, "Peca original Vetements, importada \u00b7 pronta entrega"]
    seo_t=f"{p['name']} Vetements"[:70]
    seo_d=(f"Moletom Vetements {p['name']} ({p['corpt']}), original e importado. Em ate 12x no cartao. Compre na Stivali.")[:160]
    out.append({"name":nome,"brand":"VETEMENTS","marca_header":"VETEMENTS","secao":"CAIMENTO & MATERIAL",
      "images":imgs(p["code"],p["slug"],p["nimg"]),"color":p["cor"],
      "price_brl":float(preco),"descricao":p["desc"],"caimento_material":bullets,
      "seo_title":seo_t,"seo_description":seo_d,"tags":["vetements","moletons","masculino",p["cor"].lower()],
      "sizes":br,"category_id":CAT,"weight":1.0,"stock":1})
from collections import Counter
dups=[n for n,c in Counter(x["name"] for x in out).items() if c>1]
json.dump(out,open("/home/claude/nuvemshop-stock-sync/vetements_moletons.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("gerados:",len(out),"dups:",dups)
for x in out: print(x["name"],"| R$",int(x["price_brl"]),"|",x["sizes"],"|",len(x["images"]),"fotos")
